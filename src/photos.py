"""photos.py — fetches a real, openly-licensed photograph for the issue header.

Photorealistic by construction: the header is an actual photo of a real-world
scene, found on Openverse, or Wikimedia Commons when Openverse is rate-limited
(no API key needed for either) with a concrete search query
distilled from the week's dominant theme. Public-domain/CC0 images are
preferred, CC-BY accepted; the caller gets attribution metadata back and must
credit the photographer in the article when the license requires it.

The image is center-cropped to the header aspect ratio and resized. Any
failure (network policy, no usable results) raises PhotoError so the caller
can fall back to the generative art in images.py.
"""
from __future__ import annotations
import io
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

API = "https://api.openverse.org/v1/images/"
USER_AGENT = "week-in-seed/1.0 (weekly newsletter header; contact: repo owner)"
# public domain first, then CC0, then CC-BY (needs a credit line)
_LICENSE_RANK = {"pdm": 0, "cc0": 1, "by": 2}


class PhotoError(RuntimeError):
    """No photo could be fetched — caller should fall back to abstract art."""


def _get(url: str, timeout: int = 30, attempts: int = 4) -> bytes:
    """GET with backoff on rate limits / transient server errors — Openverse's
    anonymous tier returns 429 under load, which used to drop us straight to
    the abstract-art fallback."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    for i in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == attempts - 1:
                raise
            retry_after = e.headers.get("Retry-After") if e.headers else None
            try:
                delay = float(retry_after) if retry_after else 0.0
            except ValueError:
                delay = 0.0
            if delay > 120:
                # a daily quota is exhausted (Openverse's anonymous tier allows
                # only ~10 searches/day per IP); waiting won't help this run
                raise
            time.sleep(delay or 5 * 2 ** i)  # 5s, 10s, 20s
    raise AssertionError("unreachable")


def search_photo(query: str, min_width: int = 1100) -> dict:
    """Openverse first; Wikimedia Commons if Openverse is rate-limited or empty."""
    try:
        return search_openverse(query, min_width)
    except PhotoError as e:
        print(f"[warn] {e} — trying Wikimedia Commons")
        return search_commons(query, min_width)


COMMONS_API = "https://commons.wikimedia.org/w/api.php"


def _commons_license(short_name: str) -> str | None:
    """Map Commons' LicenseShortName onto our pdm/cc0/by ranks (None = skip).
    Share-alike and non-commercial licenses are excluded, as on Openverse."""
    n = (short_name or "").strip().lower()
    if n.startswith("public domain") or n.startswith("pd"):
        return "pdm"
    if n.startswith("cc0"):
        return "cc0"
    if re.fullmatch(r"cc[ -]by[ -]\d(\.\d)?( [a-z]+)?", n):
        return "by"
    return None


def search_commons(query: str, min_width: int = 1100) -> dict:
    """Return the best Wikimedia Commons photo for `query`, shaped like an
    Openverse result (url/width/height/license/title/creator/...). No API key."""
    params = urllib.parse.urlencode({
        "action": "query", "format": "json", "generator": "search",
        "gsrsearch": f"{query} filetype:bitmap", "gsrnamespace": "6", "gsrlimit": "30",
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": "1600",
    })
    try:
        data = json.loads(_get(f"{COMMONS_API}?{params}"))
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise PhotoError(f"Wikimedia Commons search failed: {e}") from e
    pages = sorted((data.get("query") or {}).get("pages", {}).values(),
                   key=lambda p: p.get("index", 0))
    candidates = []
    for p in pages:
        info = (p.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata") or {}
        lic = _commons_license((meta.get("LicenseShortName") or {}).get("value", ""))
        w, h = info.get("width") or 0, info.get("height") or 0
        if (lic and info.get("mime") in ("image/jpeg", "image/png")
                and w >= min_width and h and w / h >= 1.2):
            creator = re.sub(r"<[^>]+>", "", (meta.get("Artist") or {}).get("value", "")).strip()
            candidates.append({
                "url": info.get("thumburl") or info.get("url"),
                "width": w, "height": h, "license": lic,
                "license_url": (meta.get("LicenseUrl") or {}).get("value", ""),
                "title": p.get("title", "").removeprefix("File:").rsplit(".", 1)[0],
                "creator": creator or "unknown",
                "foreign_landing_url": info.get("descriptionurl"),
                "_rank": p.get("index", 0),
                "provider": "Wikimedia Commons",
            })
    if not candidates:
        raise PhotoError(f"no usable Wikimedia Commons results for query {query!r}")
    # keep search relevance as the main signal; license only breaks near-ties
    candidates.sort(key=lambda r: (r["_rank"] // 5, _LICENSE_RANK[r["license"]]))
    return candidates[0]


def search_openverse(query: str, min_width: int = 1100) -> dict:
    """Return the best Openverse result for `query` (a concrete, photographable
    real-world scene — 'container ship port cranes', not 'innovation')."""
    base = {"q": query, "license": "pdm,cc0,by", "page_size": "20"}
    # Openverse's category/aspect/size metadata is sparse, so the strict
    # filters often return nothing for specific queries; retry without them
    # (min_width, the landscape check and the center-crop still guarantee a
    # usable header — the routine eyeballs the result either way).
    candidates = []
    for extra in ({"category": "photograph", "aspect_ratio": "wide", "size": "large"}, {}):
        params = urllib.parse.urlencode({**base, **extra})
        try:
            data = json.loads(_get(f"{API}?{params}"))
        except (urllib.error.URLError, OSError, ValueError) as e:
            raise PhotoError(f"Openverse search failed: {e}") from e
        candidates = [
            r for r in data.get("results", [])
            if (r.get("width") or 0) >= min_width and r.get("url")
            and r.get("license") in _LICENSE_RANK
            and (r.get("height") or 0) and r["width"] / r["height"] >= 1.2
        ]
        if candidates:
            break
    if not candidates:
        raise PhotoError(f"no usable Openverse results for query {query!r}")
    # freest license first; within a license, highest resolution
    candidates.sort(key=lambda r: (_LICENSE_RANK[r["license"]], -(r.get("width") or 0)))
    return candidates[0]


def _crop_resize(img: Image.Image, width_px: int, height_px: int) -> Image.Image:
    """Center-crop to the target aspect ratio, then resize."""
    target = width_px / height_px
    w, h = img.size
    if w / h > target:  # too wide — crop the sides
        new_w = round(h * target)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:  # too tall — crop top/bottom
        new_h = round(w / target)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))
    return img.resize((width_px, height_px), Image.LANCZOS)


def photo_header(query: str, out_path: str,
                 width_px: int = 1456, height_px: int = 819) -> dict:
    """Fetch a real photo for `query`, write it to out_path, return attribution.

    Returns {"title", "creator", "license", "license_url", "source_url",
    "attribution_required"} — when attribution_required is True the article
    must carry a photo credit line.
    """
    meta = search_photo(query)
    try:
        raw = _get(meta["url"], timeout=60)
        img = Image.open(io.BytesIO(raw))
        img.load()
    except (urllib.error.URLError, OSError) as e:
        raise PhotoError(f"photo download failed: {e}") from e
    img = _crop_resize(img.convert("RGB"), width_px, height_px)
    img.save(out_path)
    lic = meta["license"]
    return {
        "title": meta.get("title") or "Untitled",
        "creator": meta.get("creator") or "unknown",
        "license": ("Public Domain" if lic == "pdm" else lic.upper().replace("BY", "CC BY")),
        "license_url": meta.get("license_url") or "",
        "source_url": meta.get("foreign_landing_url") or meta.get("url"),
        "attribution_required": lic == "by",
        "via": meta.get("provider", "Openverse"),
    }
