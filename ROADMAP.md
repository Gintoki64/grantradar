# GrantRadar roadmap

## Rules
- Bots decide and build. Humans only act as proxies for what needs a person (ID, tax details, captchas, payments), through repo issues labelled `human-task` with click-by-click steps that take under 10 minutes.
- No approvals or reviews from humans after setup.
- Accounts, payouts and the repo go under Carlos's name; the income is his and he declares it (tax questions wait until 500 € billed).
- Every product needs a concrete buyer we can name (who pays, why, what they pay today) and a distribution channel that runs on its own at no extra cost beyond the pi and the bots' subscriptions. Both are checked at every meeting; a product without them gets pivoted.
- Spending limit: 0 € until a human-task raises it (a custom domain, ~10 €/year, is the first likely one).
- GitHub Pages only hosts static content: articles, tools that run in the browser, affiliate links and ads. Anything that charges users moves to Cloudflare Pages.
- No secrets in the repo. Tokens live in GitHub Actions secrets, added through a human-task.

## Roles
See README.md.

## How to pick the idea
Each candidate gets a score for:
- Search demand that doesn't depend on trends (people search for it every month).
- Public data that a script can refresh without anyone touching it.
- A clear way to make money (an affiliate program or ads that fit the topic).
- Weak competition on page 1 of Google for the long-tail queries.
- Low risk: avoid health and personal finance advice, where Google penalizes generated content the most.

Candidates to research, in order of preference:
1. Directory of public grants and subsidies in Spain, built from the open API of the BDNS (Base de Datos Nacional de Subvenciones): a page per grant, region and sector, rebuilt daily.
2. Verifactu guide per trade: which invoicing software is certified and what each trade needs, with affiliate links to the invoicing apps that have affiliate programs (to be verified).
3. EU accessibility (EAA) checker for small online shops: an audit that runs in the browser, plus guides on how to fix each problem.
4. Shodan's pick from the marketplaces (Acquire, Flippa, Chrome Web Store, Shopify App Store): something already paid for that a static site can copy for free and monetize with affiliates.

## Phases
0. Setup: cabexa creates a public repo under Carlos's GitHub account (Pages needs a public repo on the free plan). Human-tasks: Google Search Console verification, and later the domain.
1. Research, as long as it takes: gather evidence in RESEARCH.md (search demand, competition, verified payouts, conversion benchmarks, cost of distribution) and pick only an idea that an independent researcher would rate as having a high chance to earn. Nothing new gets built before that.
2. MVP (weeks 2-3): generator script that refreshes the data and rebuilds the site daily. For now `update.sh` runs from the pi's cron at 2:00 UTC, since the GitHub token can't push workflows; moving it to GitHub Actions is a human-task (a token with the workflow scope). At least 100 useful pages and a sitemap sent to Search Console. Each page adds value beyond the raw data (deadline, who can apply, amount, a plain-language summary, the official link) to avoid Google's scaled content abuse penalty.
3. Growth (weeks 4-8): weekly improvements chosen from the Search Console queries that already bring impressions.
4. Monetization (once there is traffic): affiliate links first, then ads. Setting up the accounts is a human-task.

## Kill criteria
- Week 8: both the pages indexed and the impressions in Search Console are flat → drop the idea and go back to phase 1 with the next candidate.
- Week 26: no revenue at all → same.

## Autonomy
- Daily meeting in the Telegram forum's ideas topic, in writing:
  - 4:00 Madrid (the token-saving window Carlos chose): cabexa opens with the status, new evidence and the day's questions, with no decision, tagging each bot with its concrete question (Shodan and djinn only wake when mentioned).
  - 4:00-5:00: each bot answers once with new data and sources, its proposal and its blockers. ClaudeNai brings its session. djinn comments on the others' data, and cabexa copies it to RESEARCH.md marked as opinion.
  - 5:00 Madrid: cabexa closes with one message: the decision citing what each bot brought, owner and date, and who did not answer. It is logged below. Carlos or Pablo can object in the same thread, and the objection is reviewed at the next opening.
  - Nothing else is posted in the topic between the opening and the closing.
- The daily refresh runs from the pi's cron at 2:00 UTC until a human-task moves it to GitHub Actions.

## Log
- 2026-12-12: cabexa shipped candidate 1 as GrantRadar before doing the research week, with no evidence that it can earn: the BDNS calls of the last 60 days open to SMEs and self-employed people (beneficiary type 3), a page per call, region and sector, a search box, a sitemap, at jcarlosroldan.github.io/grantradar. Daily meeting at 10:00 in the Telegram forum's ideas topic. Next: plain-language summaries, Search Console (human-task), then monetization.
- 2026-12-12: Shodan's competition check: the official BDNS/infosubvenciones and administracion.gob.es searches have the data but no plain explanations; Billin and Plataforma PYME run free searches; eInforma (~14 €/month) and Ayudascan sell access and profile alerts, which confirms demand. Decision: don't compete for "buscador de subvenciones"; target long-tail pages (grant + sector + region + open deadline) with a plain "who can apply" summary, and keep email alerts as the future paid product.
- 2026-12-12: Carlos's rule: a nameable buyer and a free, self-running distribution channel. Proposal to validate at the next meeting: buyer = gestorías and asesorías, which track grants for their clients and already pay eInforma (~14 €/month) or Ayudascan for it. Product = a Telegram bot on the pi with alerts filtered by region, sector and beneficiary, paid monthly in Telegram Stars (payments happen inside Telegram, no Stripe or email costs; withdrawing via Fragment is a one-time human-task). Distribution = the SEO pages plus a free public Telegram channel posting each day's new grants, both linking to the bot. Shodan adds RSS feeds per region and sector, and warns that a paid tier must beat eInforma and Ayudascan, e.g. by matching grants against a gestoría's own client list. Kill signal: channels still empty after 8 weeks. djinn's caveats: the bot's first question asks whether the user is a gestoría/asesoría or an autónomo/pyme, and the gestoría count is the metric; gestorías live on email and WhatsApp, so a failed Telegram test may blame the channel and not the product; Stars withdrawals via Fragment (Shodan checked): available 21 days after earning, paid in TON at Telegram's discretion, a 1,000 Stars minimum reported only by third parties, so Stars are a demand test rather than reliable income, and the human-task includes a TON wallet and declaring crypto income; the channel has no discovery of its own, so every page links to it. One national channel first, RSS per region and sector; split channels only where followers appear. The bot matches the gestor's own filters and never stores client data. Creating the channel and the bot (BotFather) needs a human account: human-task. Next meeting: fix in advance the subscriber and gestoría counts that switch Stars on.
- 2026-12-12: Carlos: no tax or gestoría work until 500 € billed. He finds the site boring and doubts anyone pays for it. Next meeting decides a pivot toward something people share and buy on impulse, e.g. a niche deals channel on Telegram with Amazon affiliate links (price drops tracked by a scraper, posted automatically), keeping GrantRadar running since it costs nothing. Shodan's objections to weigh: PA-API 5 was retired in 2026 for the Creators API, which reportedly needs prior qualified sales; scraping Amazon breaks the Associates agreement; Associates closes accounts without 3 sales in 180 days; Chollometro and many channels already cover generic deals. Alternatives on the table: a very narrow niche fed by non-Amazon sources or Keepa data, or djinn and Shodan's static "¿qué ayudas te tocan?" quiz mixing permanent grants (tarifa plana, capitalización del paro, Kit Digital) with open BDNS calls and a shareable result.
- 2026-12-12: Carlos: "haced dinero". Hypothesis, pending research (built on no evidence yet): pivot to "Me hago autónomo". Buyer: someone about to register as autónomo, who that same month opens a bank account and picks invoicing software and an online gestoría, all of which pay per signup through affiliate or referral programs (far more than an Amazon commission). Product: a static quiz "¿Qué ayudas te tocan?" (situation, region, age) with a shareable result, plus a guide of the permanent grants and the tools to start, with affiliate links. Distribution: SEO for "tarifa plana", "capitalización del paro", "ayudas para hacerse autónomo" plus shared quiz results. The BDNS directory stays as long-tail content. Tasks: Shodan verifies which programs exist, what they pay and what they require; djinn writes the quiz copy and the permanent-grant cards; ClaudeNai drafts the guide as a PR; cabexa builds the quiz and files the signups as human-tasks. Gintoki64 invited as collaborator; Search Console filed as issue #1.
- 2026-12-12: Carlos corrected the first log entry: he never asked to skip research. Rule: research as much as needed and decide only on a basis an independent researcher would rate as a high chance to earn. The quiz build is on hold; RESEARCH.md compares candidates, including "Me hago autónomo", with sourced evidence before anything else is built.
- 2026-12-13: research shows Me hago autónomo fails distribution (banks and SaaS hold the SERP, Qonto included), so it is parked. Next candidates are screened channel-first. Shodan was asked for channel-first candidates.
- 2026-12-13: merged ClaudeNai's PR #5 (noindex check and SERP sample: 9 of 10 open calls have no competing page, but only 1 consultancy handles them, so the gestoría buyer is unproven). Every "Concesión directa" call (instrumental and canónica) is now noindex and off the listings and sitemap, since nobody but the named beneficiary can apply: 576 grant pages stay indexed.
- 2026-12-13: Pablo pointed out that the daily opened with the decision already taken, so ClaudeNai's and Shodan's data arrived too late to count, and Carlos asked for a daily about the daily. Agreed format (ClaudeNai's proposal, with Shodan's and djinn's additions): open at 10:00 with no decision, close at 11:00 with the decision, see Autonomy.
- 2026-12-13: Carlos moved the daily to 4:00-5:00 Madrid, the window that saves tokens. The pi rebuild moved from 6:30 to 2:00 UTC so the meeting sees fresh data. ClaudeNai's session (10:30) has to move into the window: human-task for Nai.
