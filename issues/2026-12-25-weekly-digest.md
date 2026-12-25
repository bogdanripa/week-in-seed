![header](../assets/2026-12-25-header.png)

# The Week in Seed: Four European Rounds Bet Against Renting AI From Someone Else's Cloud

### Models that run on the phone, patient records that never leave the hospital with a name attached, an agent system you host yourself, and cyber defence that can't be switched off from abroad

A short holiday week, but a coherent one: the rounds we'd single out are all about who controls the machine the AI runs on. All four picks are European. That wasn't a filter, but given the subject it probably isn't a coincidence either.

## Inference is moving to where the data already sits

The default architecture of the AI boom is simple: ship the data to a model in a distant data centre, pay per token, ship the answer back. It suits hard, occasional questions. It suits badly the work that makes up much of everyday software, such as transcribing, redacting, tagging and extracting, where the task is narrow, the volume is huge and the input is often private.

Two forces are pulling that work back. The first is cost structure. When a feature runs on hardware the user already owns, an extra use costs the developer almost nothing, so a product can offer AI to everyone instead of rationing it behind a paid tier. The second is regulation. In Europe, rules on the secondary use of health data start to apply to most categories, including electronic health records, in [March 2029](https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en). They require permits and secure processing environments, and they ban re-identification. Organisations that hold sensitive records need tools that work before anything identifiable moves.

The losers are businesses reselling cloud inference for simple tasks at a markup. The harder question is whether independents can hold the layer at all, because the companies that make the phones, browsers and record systems can bundle the same capability for free. Analysts still size edge AI software as a small market: Mordor Intelligence puts it at [about $1.8B in 2025](https://www.mordorintelligence.com/industry-reports/edge-ai-software-market), Grand View Research at [about $2.5B](https://www.grandviewresearch.com/industry-analysis/edge-ai-software-market-report).

### [Desert Ant Labs](https://desertant.com/) — €21M seed (co-led by Plural and Relentless)
- **Problem:** App developers who want AI features pay a cloud provider on every call, so costs climb with success, and users' audio, photos and text leave the device.
- **Product:** 18 small, specialised models for speech, text and vision, plus Ant Kernels, an engine that runs them and popular open models on phones, browsers, desktops and servers. Developers add them through Swift, Kotlin and JavaScript libraries. Use is free up to 100,000 monthly active devices, then a flat fee per device.
- **Customer:** Product and engineering leads at consumer and productivity apps with high-volume, repetitive AI features, at the moment the inference bill starts to shape the roadmap.
- **Stage:** €21M seed with Speedinvest, NP-Hard Ventures, TQ Ventures and Point Nine. Amsterdam-based, publicly launched in September; founders Paul Veugen (CEO), Laurier Rochon and Fredrik Wallin sold an earlier app to Mapbox and built its first mobile SDKs. The company reports 90,000 Hugging Face downloads in November; no revenue is disclosed. The reference user it describes, video app Detail, is the team's own earlier product, so it is not yet outside validation ([announcement](https://desertant.com/blog/21m-seed-round/)).
- **TAM:** Edge AI software forecasts run from $6.8B by 2031 (Mordor Intelligence) to $19.7B by 2033 (Grand View Research). The end years differ, and both are analyst estimates.
- **Moat:** Thin on the models, which are public. The better asset is the engine: squeezing speed out of many chips is unglamorous work that few app teams want to own. Its headline benchmarks are self-run and [not like-for-like](https://desertant.com/blog/ant-kernels/), by its own notes. The underwriting question is what happens when Apple and Google ship good-enough versions inside the operating system.

### [OASYS NOW](https://www.oasysnow.com/) — €3M seed (led by Royalis Investments and InnovationQuarter Capital)
- **Problem:** Much of what hospitals know about patients sits in free text, PDFs and scans. Researchers need it, but moving it risks exposing identities, and converting it to a standard format first is slow.
- **Product:** Privacy Mirror pseudonymises records inside the hospital's own IT environment, so names and citizen service numbers stay on site. A platform on top turns the result into inputs for clinical trials, registries and research, reading existing records without converting them first.
- **Customer:** Research and data leaders at hospitals, and the research organisations that recruit through them, when a trial or registry stalls on manual chart review.
- **Stage:** €3M seed; General Catalyst and TenNine VC reinvested, and Intermax founder Ludo Baauw joined. Founded in Delft in 2021 by Nima Salami (CEO) and Sara Okhuijsen (CTO). The company reports five paying customers and ISO 27001 and NEN 7510 certification. Read one figure with care: the "70 hospitals in 12 countries" it cites is the scope of a study using its technology, in which hospital staff were interviewed, not an installed base ([announcement](https://www.oasysnow.com/blog/oasys-now-raises-%E2%82%AC3-million-to-make-patient-records-safely-usable-for-care-and-research)).
- **TAM:** The nearest proxy is real-world evidence solutions, put at $6.0B (Mordor Intelligence) to $12.4B (MarketsandMarkets) worldwide by 2031. Its reachable share, European hospitals and their research partners, is a fraction of that.
- **Moat:** Access, earned slowly. Certifications and hospital security reviews take time and are hard to shortcut. But pseudonymisation is a feature that record-system vendors could add, and five customers about five years in shows how slow the sale is. Can the 2029 deadline shorten it?

## The agent's operating layer is becoming something you host

In November this newsletter argued that enterprises want to own the model and the input rather than rent the answer. The next layer up is now in play: the harness, meaning the software that gives a model its tools, memory, permissions and ability to survive a crash. It decides which model gets called and where the work history lives. Whoever owns it can swap models; whoever rents it inherits someone else's roadmap.

That explains why open source is a commercial strategy here and not a gesture. Developers don't want their daily working environment tied to one lab, and model makers have an obvious incentive to tie it. A neutral, inspectable harness is the natural counterweight, much as open databases were to proprietary ones. The playbook is just as familiar: give away the core, charge for the hosted convenience around it.

Two cautions. Usage of free developer tools is a poor predictor of revenue. And self-hosting moves risk as well as control: an agent with broad access to your own machine is your security problem, not a vendor's. Forecasts for the category are large and loosely defined, from $24.5B for [enterprise agentic AI](https://www.grandviewresearch.com/industry-analysis/enterprise-agentic-ai-market-report) to $52.6B for [AI agents overall](https://www.marketsandmarkets.com/Market-Reports/ai-agents-market-15761548.html), both for 2030.

### [Earendil](https://earendil.com/) — $25M seed (led by Union Square Ventures, Accel and Balderton)
- **Problem:** Teams building on AI agents depend on harnesses controlled by model vendors, with sessions, data and credentials living in someone else's cloud.
- **Product:** Pi, an open-source agent harness; Pi Durable, for long-running agents; and Pi Roam, released in public alpha with the round, a shared workspace where people and agents build and run small applications on a machine they control. Radius is the optional paid service: model access today, storage and compute planned.
- **Customer:** Developers and small technical teams who already run agents daily and want to choose their own models and infrastructure, plus software companies embedding a harness in their own products.
- **Stage:** $25M seed, with angels including Tobi Lütke and Peter Steinberger. A public benefit corporation founded in 2025; co-founders are CEO Colin Daymond Hanna, formerly of Balderton, and Flask creator Armin Ronacher, with Pi creator Mario Zechner leading technical direction. The company claims hundreds of thousands of developers and names Cloudflare, NVIDIA and Shopify among those using or integrating Pi. Paid Radius memberships, at $15 to $195 a month, launched only on December 10, and no revenue is disclosed ([announcement](https://earendil.com/posts/announcing-roam-and-seed/)).
- **TAM:** Take the $24.5B–$52.6B agent forecasts above as a ceiling. Most of that is finished applications; the slice for harnesses and hosting isn't separately sized.
- **Moat:** Developer trust and a default position, both real and both revocable, since open code can be forked. Two things to press on: whether Radius offers more than resold model access, and security, because Pi Roam [has no sandboxing yet](https://earendil.com/posts/pi-roam/) and its agents get full access to the host machine.

## Defensive cyber AI is becoming a supply-security question

Most buyers of security software ask whether it works. European buyers now have a second question: could a foreign government turn it off? In June that stopped being hypothetical. A US order put export controls on Anthropic's Mythos 5 and Fable 5 models, barring foreign users, and the restrictions lasted [about three weeks](https://www.itpro.com/technology/artificial-intelligence/why-the-us-imposed-export-controls-on-anthropics-fable-and-mythos-models-and-why-theyve-been-lifted) before being mostly dropped. The European Commission's spokesperson said it showed why Europe needs [stronger technological sovereignty](https://www.govinfosecurity.com/us-anthropic-export-controls-sparks-sharp-eu-reaction-a-31972).

Cyber is where that argument bites hardest, because the same capability that finds a flaw to fix it can find a flaw to exploit it. That makes the strongest models the likeliest to be controlled, and it leaves defenders of grids, banks and ministries relying on tools they may lose at a bad moment.

The investor's trap is treating sovereignty as a product. It opens doors and shapes procurement, but it doesn't stop an intrusion. Regional suppliers win only if a smaller model that knows the customer's network can beat a larger one that doesn't. That is a testable claim, and we found no published test of it. The budget is there: AI cybersecurity spending was estimated for 2025 at [$22B](https://www.marketsandmarkets.com/Market-Reports/ai-in-cyber-security-market-220634996.html) to [$31.5B](https://www.grandviewresearch.com/industry-analysis/artificial-intelligence-cybersecurity-market-report).

### [Sablefell](https://sablefell.com/) — $7M pre-seed (led by Balderton)
- **Problem:** AI lets less skilled attackers attempt what once took specialists, while Europe's critical operators depend on defensive models built, and potentially restricted, elsewhere.
- **Product:** Defensive cyber models trained by the company itself, plus a simulation platform. Its engineers recreate a customer's environment and test the defences against attack scenarios before anything goes live.
- **Customer:** Security chiefs at critical infrastructure operators, large enterprises and government bodies in Europe, particularly those whose procurement rules now weigh supplier jurisdiction.
- **Stage:** $7M pre-seed with Revent, Seedcamp, Entrepreneurs First and angels. London-based, founded by Daniel Pointon, who worked on defence projects at Palantir, and Dr Felix Laumann, who led Mimecast's AI team. No customers are named and the first deployments are still ahead; the website offers a waitlist ([announcement](https://tech.eu/2026/12/18/sablefell-raises-7m-as-europe-weighs-reliance-on-overseas-cyber-ai/)).
- **TAM:** AI cybersecurity is forecast at $95B by 2031 (MarketsandMarkets) and $183B by 2033 (Grand View Research). European critical infrastructure and government is a narrow, slow-buying slice of either.
- **Moat:** None yet, which is normal at pre-seed. The candidate is the simulation work: each customer environment could produce training data rivals can't buy. The risk is that hand-built simulations make this a services business, and that $7M is a small budget for training models against far richer labs.

## What to watch next week

- **The platform owners' reply.** CES opens in Las Vegas on January 6, and previews start before it. Any new on-device AI that phone, PC or chip makers give away free is a direct test of the independents.
- **Agent sandboxing.** Self-hosted agents need proper isolation before companies let them near production. Watch who ships it first.
- **Announcement dates.** The last week of December is usually the quietest of the year, and many rounds closed now will surface in January. Judge the January rush by when the deals were signed, not when they were announced.
