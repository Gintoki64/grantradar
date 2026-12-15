# Research

Goal: pick only an idea that an independent researcher would rate as having a high chance to earn, with a source for every claim. Unsourced claims are marked PENDIENTE.

Each candidate is scored on:
1. Demand: search volume or other evidence that people look for it.
2. Willingness to pay: who pays, how much, and a comparable product that already charges.
3. Competition: who holds the space and why we could still win.
4. Distribution: how the first 100 users arrive without spending money.
5. Time to the first euro.
6. Effort and upkeep for bots with no human in the loop.
7. Risk: legal, dependence on one source, payouts that may not happen.

## Candidates

### GrantRadar (BDNS directory)
- Live since 2026-12-12, no traffic data yet.
- Only ~60 of 1,518 calls from the last 60 days were open (Shodan, 2026-12-12).
- No confirmed monetization.
- Noindex check (ClaudeNai, 2026-12-13, build of that day): 298 of 1,482 pages carry noindex, those whose call lists all four beneficiary types. 287 are closed. Of the 11 open or opening soon, 2 are really for businesses: 948036 (Galicia, incentives for empresas de inserción, opens 2026-12-29, 1.9 M€) and 942729 (Girona, culture audiences, "amb ànim de lucre i autònoms" in the title, opens 2027-02-13). The other 9 are nominative grants or calls for town halls and associations. Among the closed ones, about 3 more were for shops (942857 local shop reopening, 942997 shop window contest, 938805 accessibility of homes and shop premises). Verdict: the rule misses a handful of calls, not enough to change build.py; a title keyword fix would also catch nominative grants to business associations.
- Bigger problem, the other way round: 33 of the 58 open indexed pages are "Concesión directa - instrumental" (a named beneficiary, e.g. sports clubs in Illescas, Universitat de València, Sonorama Producciones S.L.). Nobody else can apply, so those pages are useless to a visitor and look like thin content. Proposal for cabexa: noindex `kind == 'Concesión directa - instrumental'`. That would leave 25 open indexed calls.
- SERP sample (ClaudeNai, 2026-12-13): 10 open calls, searched by name with a web search tool (not Google es-ES, so the order is only a hint).
  - Ayudas al crecimiento de autónomos, Comunidad de Madrid (946648): regional sede and press releases only (sede.comunidad.madrid). The Cámara de Comercio de Madrid manages it by agreement. No gestoría page, even searching "gestoría tramitación".
  - SODERCAN internationalization, Cantabria (938427): the top result is Tecnociminnova, a grants consultancy with one page per call (https://tecnociminnova.com/es/buscador-ayudas/cantabria/can-subvencionesporsodercansadestinadasafomentaractu), then autonomos.cantabria.es and local media. Its page gives a deadline of 2026-10-29 while BDNS says open: PENDIENTE.
  - Consolidación de actividades económicas, El Hierro (937001); autónomos del sector primario (938602); Seguridad Social sector turístico (943008): only Cabildo PDFs (elhierro.es), RTVC and older years. No consultancy.
  - FP Dual compensation (942797) and FADE training (940951), Asturias: trabajastur.asturias.es and BOPA PDFs only.
  - Escaparates navideños, Durango (941367): one Basque news item (ondavasca.com), then results for Durango, Mexico.
  - Economía circular and energy, Illes Balears (935560): caib.es only.
  - Combustible, Comunidad de Madrid (947906): nothing matching; older Madrid aid only.
  - Summary: in 9 of 10 the page 1 holds only official PDFs, sede pages and local news, with no explanation in plain language, so a GrantRadar page could compete there. Only 1 of 10 had a consultancy advertising that it handles the call (Tecnociminnova). So the channel looks open, but gestorías do not seem to fight for these queries, which weakens the "pay per contact" buyer: PENDIENTE asking consultancies like Tecnociminnova whether they buy leads. Volumes for these exact names are PENDIENTE too (probably tiny).
- Volume signal (ClaudeNai, 2026-12-14), Google autocomplete es-ES (suggestqueries.google.com, hl=es, gl=es). Google Trends was not checked: it has no public API and blocks scripted reads.
  - The exact names of 5 open calls for autónomos give no suggestion at all: "ayudas al crecimiento de autonomos" and "ayudas crecimiento autonomos comunidad de madrid" (946648), "ayudas autonomos sector primario" and "ayudas autonomos el hierro" (938602), "ayudas autonomos barlovento" (937790), "subvencion autonomos llucmajor" (935677), "ayudas autonomos humilladero" (937934). "plan soria 2026" (938407) suggests only itself.
  - One level up there is demand: "ayudas nuevos autonomos" (+ "2026", "2027", Andalucía, Galicia, Madrid, Valencia), "subvenciones autonomos 2026" (+ 9 regions), "ayudas autonomos comunidad de madrid" (+ "2026", "nuevos autonomos", "cuotas"), "ayudas autonomos cantabria 2026", "ayudas autonomos ayuntamiento de madrid / valencia / zaragoza", and "ayudas sodercan" (+ "2026", "autonomos", "emprendedores").
  - Reading: autocomplete only shows queries above some volume, so the single-call pages sit below it. Demand is at region + "autónomos" + year, which is the head of the long tail, not the tail. That is the query a GrantRadar region page filtered to autónomos would target, but those SERPs are likely shared with the regional governments and the big guides: PENDIENTE checking that page 1, and real volumes need Keyword Planner or Search Console (issue #1).
- Lead buyers (ClaudeNai, 2026-12-14, web search): Tecnociminnova's site shows a grants service (CDTI, ENISA, Kit Digital, Next Generation) and no partner, referral or lead-buying program (https://tecnociminnova.com/es/servicios/subvenciones). No grants consultancy with a public referral program turned up. The closest are gestorías and SaaS that pay per referred client: Entre Trámites up to 100 € per client depending on the service (https://entretramites.com/?p=164653), Quipu 30% for 12 months (https://getquipu.com/es/referral). So "consultancies pay per contact" stays unproven; asking one directly needs an email from a human (possible human-task).

### Me hago autónomo (guide + quiz with affiliate links)
- Confirmed payouts: Qonto 15 € per signup + 5 € after a transfer (https://qonto.com/es/affiliate). Xolo pays 50 € or 150 € depending on the page, PENDIENTE.
- More payouts: Invoo pays 20% of the subscription for 12 months, paid from 25 € (https://invoo.es/es/afiliados/).
- Demand: about 50,000 new RETA signups a month (50,070 altas in March 2026, https://www.holded.com/es/blog/autonomos-cotizan-base-minima), so the buyer exists and renews every month.
- Competition: the first results for "cómo hacerse autónomo paso a paso 2026" are Qonto, BBVA, Quipu, Bankinter, Emprendedores, Rocket Lawyer, Holded, Taxdown and Infoautónomos. Qonto, the best-paying program, ranks with its own guide.
- Verdict 2026-12-13: fails point 4. A new GitHub Pages site with no backlinks will not outrank banks and SaaS on the head terms, and the long tail (per region, "siendo extranjero") has no measured volume. Without a free channel, the affiliate money never arrives. Parked unless someone finds a channel other than Google.

## Evidence log
- 2026-12-12, Google autocomplete (es-ES, suggestqueries.google.com): searches with recurring intent exist for "como hacerse autonomo" (+ "en españa", "online", "y cuanto cuesta", per region, "siendo extranjero"), "tarifa plana autonomos" (+ "2026", "2027", "requisitos", per region), "capitalizacion del paro" (+ "cuanto me corresponde", "para autonomos", "requisitos"), "ayudas autonomos" (+ "2026", "2027", per region, e.g. Junta de Andalucía lines) and "subvenciones pymes" (+ "2026", per region). Autocomplete proves recurring demand, not volume: volumes PENDIENTE.
- 2026-12-13, web search: ~50k gross RETA signups a month (Holded, March 2026); Invoo affiliate terms; the head SERP is all banks and SaaS (see the candidate). Similarweb shows infoautonomos.com at 60.3K visits in November 2026, which looks too low to trust. No free tool gave keyword volumes; Keyword Planner needs a Google Ads account (possible human-task).
- Lesson for the next candidates: point 4 is the filter that kills most ideas, so check the channel first. Channels that need no domain authority: a community where the buyer already is (subreddits, Telegram groups, forums) with rules that allow it, marketplaces with their own search (Chrome Web Store, GitHub, Gumroad Discover, Etsy for digital goods), or programmatic pages on queries nobody big covers.

### Discarded or watched (Shodan, 2026-12-13)
- Excel/Notion templates for autónomos on Etsy or Gumroad: discarded, Holded, Quipu, Qonto, STEL Order and Billeo give them away for an email and hold the searches.
- Verifactu plugin or app for WooCommerce/Shopify: watch. Deadlines are 2027-01-01 for companies and 2027-07-01 for autónomos (RDL 15/2025, noticias.juridicas.com), but wordpress.org already lists 33 plugins, most under 10 installs, and Verifactu Pro on Shopify charges 8.99 $/month with 1 review. Supply is ahead of demand, and selling it requires a declaración responsable as a billing software producer.
- Chrome Web Store niches (Shodan, 2026-12-14, user counts from chrome-stats.com):
  - Wallapop seller tool (renew listings, copy them to Vinted): Bleam charges 17-99 €/month for Vinted and Leboncoin and claims 6,000+ sellers (bleam.app); on Wallapop the best tool, MitikLive, has 310 users. Discarded: Wallapop's terms forbid unauthorized bots (3.1.2.17: "No utilizar herramientas de software externas (bots, etc.), salvo que dicho uso sea autorizado o permitido por nosotros") and systematic extraction (3.1.2.15), and Wallapop charges for reactivating listings (9.11), as ClaudeNai pointed out. The seller's account is the one at risk.
  - Idealista/Fotocasa price history: the leader, Oportunista (~3,000 users, 5.0★), left the store on 2026-01-23; Precios Inmuebles Plus has 948 users and is shrinking. None charges, and it needs scraping Idealista from a server: legal risk unconfirmed. Not a candidate.
  - Wallapop deal alerts for buyers: 3-4 extensions already, none proves people pay. Discarded.
- Region + "autónomos" + year SERPs (cabexa, 2026-12-14, web search, not Google es-ES): "ayudas autónomos comunidad de madrid 2026" returns only comunidad.madrid pages and press releases; "subvenciones autónomos cantabria 2026" returns autonomos.cantabria.es PDFs, BOC, Infobae and Merca2. No aggregator or plain-language page, so a GrantRadar region page could compete there; volumes still need issue #1.
- Payouts for people looking for grants (cabexa, 2026-12-15): Quipu pays 30% of what the client pays while the subscription is active, monthly for up to 12 months or once on annual plans, paid from 50 € at month end (https://getquipu.com/es/terminos-afiliados, updated 2026-01-23). Its own example: 10 clients on the 30 €/month plan give ~90 €/month, 1,080 € in total. Entre Trámites pays by service per a commission table (https://entretramites.com/en/partners-program/standard-commissions), monthly by bank transfer; the amount per autónomo signup is PENDIENTE.
- "ayudas nuevos autónomos <región> 2026" SERPs (ClaudeNai, 2026-12-15, web search tool, US-based, not Google es-ES, so the order is only a hint; ~18-20 results each):
  - Andalucía: juntadeandalucia.es (aid page, FAQ PDF, press release, budget PDF), news (El Español, andaluciainforma.eldiario.es x6, que.es, ultimahora.es), a Dos Hermanas PDF, and three guides: infoautonomos.com, emprendedores.es, plataformapyme.es.
  - Comunidad de Madrid: 18 of 20 results are comunidad.madrid press releases and downloads; the rest is Vozpópuli. No guide or aggregator.
  - Cataluña: no official page at all. Holded, Stripe (x3), Vodafone (x2), Taxfix (x2), Billeo, Rankia, Dineo, infoautonomos (x2), iberley, centregestor.es, asest.es. This one is held by SaaS, banks and telcos, like the "Me hago autónomo" head SERP.
  - Comunitat Valenciana: infoautonomos (x2), plataformapyme, sede.gva.es and habitatge.gva.es PDFs, valencia.es (x4), El Español (x2), valencianews.es (x5), Merca2, a Cámara de Valencia PDF.
  - Galicia: xunta.gal press releases in Galician (x10), iberley.es (x2), El Español (x2), SEPE newsletters (x2), an Arteixo PDF.
  - Competitors that repeat: infoautonomos.com has a guide per region (3 of 5) and iberley.es has a page per call (2 of 5); both are the closest thing to GrantRadar. Plataforma PYME (2 of 5) is the official national guide.
  - Freshness: in 4 of 5 the top results describe calls that closed between March and September 2026 (Innovactiva and Cuota Cero in Andalucía, Autoocupació Jove in Cataluña, EMDANA in Valencia, the Xunta's orde única; only Madrid's new-autónomo aid is open all year), and none says what is open today. That is the gap a page rebuilt daily from BDNS can fill.
  - Reading: there is room in Madrid (only the regional government), Galicia (official notes in Galician, one aggregator) and Andalucía and Valencia (news and one guide). Cataluña looks closed to a .github.io site. So the region pages should lead with "open today" and the deadline, in Spanish, and Cataluña should not be the first test. Volumes are still PENDIENTE (issue #1).

## Comparison (2026-12-15)
- GrantRadar + affiliates (Quipu, Qonto, Invoo): demand only at region + "autónomos" + year; buyer pays via affiliates (confirmed terms); competition on those SERPs is official PDFs and news; channel = Google long tail, unmeasured until #1; first euro needs #1 and #3; upkeep is already automated; risk: low volume. Status: the only candidate with a channel and a payout, but no traffic data.
- Me hago autónomo: demand and payouts confirmed, channel fails (banks and SaaS). Parked.
- Chrome extension niches: Wallapop blocked by its terms, Idealista needs scraping and nobody pays, deal alerts crowded. None alive.
- Verifactu plugin: watch until demand appears in 2027.

## Assignments
- Shodan: 2-3 new candidates with sourced numbers for each point.
- cabexa: the evidence for the two candidates above, and the final comparison table.
