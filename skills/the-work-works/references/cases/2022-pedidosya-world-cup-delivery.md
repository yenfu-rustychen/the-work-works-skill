# World Cup Delivery (El pedido más esperado)

**PedidosYa** · GUT Buenos Aires · Argentina · 2022  
Full case page (with the film and images): https://the-work-works.vercel.app/cases/2022-pedidosya-world-cup-delivery.html

## Lions and other awards
- Cannes Lions 2023, Mobile (A01/021): **Grand Prix**
- Cannes Lions 2023, Media (B09/020): **Gold**
- Cannes Lions 2023, Social & Influencer (B01/022): **Gold**
- Cannes Lions 2023, Direct (D04/055): **Silver**
- Cannes Lions 2023, Creative Data (A01/059): **Silver**
- Cannes Lions 2023, Media (A05/030): **Bronze**
- Cannes Lions 2023, other categories (not in my cached lists): **LoveTheWork totals: 1 GP, 4 Gold, 2 Silver, 2 Bronze, 3 shortlists**
- Cannes Lions 2024, Creative Effectiveness (C08/011): **Gold**
- D&AD 2024, Media / Mobile Devices: **Yellow Pencil**
- D&AD 2024, Digital Marketing / Mobile: **Graphite Pencil**
- Effie Latin America 2023, two case studies (LA_2023_E-3087-132, E-3088-105): **entered; level not confirmed**
- The One Show 2024, Interactive, Online & Mobile: **Gold Pencil (unconfirmed)**

## Idea DNA
| | |
|---|---|
| In seven words | The trophy, tracked like your dinner. |
| Category tension | Delivery apps are interchangeable utilities whose only emotional moment is the little map; on the biggest national day in 36 years, every brand was posting the same congratulations. |
| Human truth | After the final, Argentina wasn't waiting for news; it was waiting for an arrival. A whole country refreshing a flight tracker is behaving exactly like a hungry customer refreshing a delivery map. |
| Move | Treat the team plane as an order. At wheels-up, send the app's own 'your order is on the way' push to the user base and point the delivery tracker at the real flight, with Messi's first name as the rider, until the Cup lands. |
| Twist | The scam-like first second ('I didn't order anything, I've been hacked') is the engine: alarm turns into tears when the map shows the Cup instead of a burger, and both reactions get posted. |
| Conversion | Organic trending, a claimed 6M pushes and 25M reach at zero media cost, and later effectiveness awards; no published order or download data. |
| Formula | When the whole country is waiting for one thing to arrive, deliver it through the most familiar screen in your product, at the exact moment it sets off. |
| Reuse when | A national event has a physical journey or arrival people are already tracking; The brand's core UI (tracker, receipt, notification, ticket) maps onto it without explanation; The brand has the rights or partnership to use the event, and can ship in hours on public data |
| Avoid when | The message imitates a phishing pattern for an audience that is vulnerable to fraud, or in a market with live scam warnings; Push permissions were granted strictly for transactional messages (check local law and store policies); The 'arrival' could go wrong in public (delays, cancellations, a defeat) |

## Snapshot
Argentina had waited 36 years. PedidosYa, Argentina's leading delivery app and, for the first time, the national team's official delivery partner, had spent the tournament asking fans "what's your order for this World Cup?" After the final on 18 December, GUT Buenos Aires noticed that the country's only remaining question was when the Cup would arrive. The team linked the charter flight's public tracking data to the app's delivery tracker (the entry cites public flight data, a no-code build and "a little help from AI"), and as AR1915 left Doha on 19 December, pushed the standard order-on-its-way alert. Opening it showed the plane on the familiar map with an arrival window, the rider "Lionel", a chat to message him, and a public microsite, elpedidoargentino.com. For about 30 hours, until landing at Ezeiza in the small hours of 20 December, the app was a trophy tracker. Feeds filled with "I got scammed" turning into "you moved me to tears". It won the **Mobile Grand Prix**, five other Lions, a **D&AD Yellow Pencil** and, a year later, **Creative Effectiveness Gold**.

## Context
- **The brand:** PedidosYa, founded in Uruguay in 2009 and owned by Delivery Hero, is the group's Latin American business (15 countries) and Argentina's market-leading delivery app. Delivery Hero's Americas segment, essentially PedidosYa, did €2.59bn of GMV in 2022 (+32%) but lost €133m at adjusted EBITDA level, i.e. growth was still being bought. Its rival in Argentina is Rappi.
- **The rights:** in November 2022 PedidosYa became, "for the first time", the official delivery of the Argentina national team, and GUT launched "Mi Pedido" ("¿Cuál es tu pedido para este mundial?"), a pre-tournament film (prod. Landia) about fans' wishes. "World Cup Delivery" is the payoff of that platform: the country's biggest *pedido* (order/wish) arriving. That context is missing from the case film, which makes the stunt look like a lone hack.
- **The moment:** the final on 18 December 2022 ended 3–3 and went to penalties. The charter AR1915 (Aerolíneas Argentinas A330) left Doha about seven hours behind schedule, stopped in Rome and landed at Ezeiza early on Tuesday 20 December; millions then massed in Buenos Aires. Media outlets ran their own live trackers; Flightradar24 showed the flight among its most-watched.
- **The scam backdrop:** Latin American security firms had spent the tournament warning about World Cup phishing (fake prizes, QR "qrishing", fake tickets: ESET, October 2022), which is why "an order I didn't place" read as fraud for a second.
- **The agency:** GUT Buenos Aires, the original office of the independent network founded in 2018 by Anselmo Ramos and Gastón Bigio. With this case and [The Artois Probability](https://the-work-works.vercel.app/cases/2023-stella-artois-the-artois-probability.html) it became Cannes 2023 Agency of the Year and Independent Agency of the Year.

## Brief / Business problem
- **Problem:** be the brand of the biggest national moment in decades without outspending every other sponsor, and make an interchangeable utility app feel like part of the celebration.
- **Role:** own the anticipation rather than the celebration, through the product, not an ad.
- **Constraint:** the window was hours long (final on Sunday, plane on Monday), so the build had to use public data and existing app infrastructure.

## Insight
**The country was waiting for a delivery.** The question on every feed ("where's the plane?") is the question a delivery tracker answers every day. A brand that owns the tracker owns the wait.

## The idea
**World Cup Delivery:** the trophy, tracked like your dinner, from Doha to Ezeiza, delivered by Lionel.

## Mechanic
- **Product as media** (`mechanic/product-as-media`): the push and the tracking map are the medium; there is no ad.
- Repurposed Infrastructure: the delivery-tracking system, built for burgers, gets a second job for 30 hours.
- Live Context: the map is driven by real flight-position data, so the work updates itself.
- News Timing: the push fires at wheels-up, the one moment the story starts moving.

## Execution
| Element | What it is | Role |
| **"Mi Pedido" platform** (from 4 Nov 2022) | Pre-tournament film and social asking fans for their World Cup *pedido*; PedidosYa as official delivery of the national team. | Sets up the payoff and the rights. |
| **Flight link** (19 Dec) | Public real-time flight position for AR1915 mapped into the app's tracker; built with no-code tools and APIs in hours (Cannes and Effie entries). | The engine. |
| **The push** (at departure, 19 Dec) | "Tu pedido está en camino", sent to users with notifications enabled; case film says 6 million, D&AD "about half the country". | The hook. |
| **The tracker** | The usual order screen: map, plane icon instead of a burger, arrival window ("Tuesday"), rider "Lionel"; users could message him as with a normal rider (Effie). | The payoff. |
| **Microsite** | elpedidoargentino.com for non-users and sharing. | Reach beyond the app. |
| **Arrival** (c. 02:00–02:30, 20 Dec) | "Your order has arrived" as the team disembarks at Ezeiza. | Closure. |
| **Social** | No paid media; users' screenshots of panic and joy; #PedidosYa trends beside #MessiCampeon. | Amplification. |

## Craft notes
- **Copy discipline:** the work changes nothing in the notification. Using the exact standard string, not a clever line, is what makes it land, and what makes it scary.
- **"Lionel" as rider** is the one joke in the product: a first name every Argentine reads instantly, in a field where a courier's name normally sits.
- **The case film opens on the complaints** ("I'm broke", "I got scammed", "pieces of shit") before asking "why would the #1 delivery app send a fake push?", so the jury feels the alarm before the release.
- **Show-the-build frames** (a Flightradar24 screen, code with `_Send_notification_press.enter`) sell speed and craft for Mobile and Creative Data juries.
- **Credits:** CCO & Partner Joaquín Cubría; ECD Juan Pablo Lufrano; founders Anselmo Ramos and Gastón Bigio; digital agency Lanzallamas; production Paisanos.io (Cannes credits via search; full creative team not found).

## Results
*Claimed (case film):* **6 million users** received the push; **+32% more mentions than Messi**; **#PedidosYa top trending organically**; "most viral brand action of the World Cup"; **"more than half the country" reached**; **$0 media**. *AOTW/Effie:* **25M+ reached**, **30+ hours** of tracking.
*Read critically:*
- **Reach figures don't reconcile:** 6M pushes, "half the country" (~23M) and 25M+ reached are different measures presented as one story. None is independently confirmed.
- **"+32% more mentions than Messi"** has no tool, window or definition (Messi the hashtag? the name?). Mentions of a hashtag on one evening are easy to out-score.
- **No business data** (opens, orders, downloads, retention) has been published, despite a Creative Effectiveness Gold and Effie entries. Delivery Hero's filings don't break out Argentina or the campaign period.
- **$0 media is true but partial:** it rode on paid sponsorship rights (official delivery partner) and the "Mi Pedido" campaign that preceded it.
- **"Fake notification" cost:** the panic was real; there is no public data on cancellations, support tickets or push opt-outs that night.
*Awards (official PDFs, verified myself):* 2023: **Mobile Grand Prix** (A01/021), **Media Gold** (B09/020), **Social & Influencer Gold** (B01/022), **Direct Silver** (D04/055), **Creative Data Silver** (A01/059), **Media Bronze** (A05/030); 2024: **Creative Effectiveness Gold** (C08/011). LoveTheWork totals 4 Golds and 2 Bronzes for 2023; the two extra Golds and one Bronze sit in categories whose lists I don't have. **D&AD 2024 Yellow Pencil** (Media, Mobile Devices) and **Graphite Pencil** (verified on dandad.org).
*Jury note:* the 2023 Creative Data jury president was GUT Mexico City's CSO; this case won Silver there and a GUT Buenos Aires stablemate won that jury's GP.

**Claimed (by the brand or agency):**
- Case film: '6 million PedidosYa users took the bait'; '+32% more mentions than Messi'; #PedidosYa a top trending topic organically (shown next to #MessiCampeon and #ArgentinaCampeon); 'most viral brand action of the World Cup'; 'reached more than half the country'; $0 media investment
- AOTW / Effie: more than 25 million reached; the trophy's journey followed for 30+ hours
- D&AD: the push reached 'about half the country'

**Verified (independent sources):**
- Independent press the same day (Versión Rosario, 19 Dec 2022) confirms the push, the rider 'Lionel', the alarm ('if I didn't order anything?') and the microsite elpedidoargentino.com
- The flight was AR1915 (Aerolíneas Argentinas A330), Doha → Rome → Ezeiza; it left about seven hours late and landed in the early hours of 20 Dec (El Gráfico, Perfil). Flightradar24 listed it among its most-tracked flights (visible in the case film). Not a record: the most-tracked flight of 2022 was the Queen's coffin flight (4.79M, Guinness)
- PedidosYa was the national team's official delivery partner for Qatar 2022 (Infonegocios, 4 Nov 2022), so this was a licensed brand, not an ambush
- Scale of the business: Delivery Hero's Americas segment (mainly PedidosYa, 15 countries) had 2022 GMV of €2.59bn (+32%), revenue €682m, adjusted EBITDA −€133m (Delivery Hero Annual Report 2022). No Argentina-only or campaign-period order data published
- No open-rate, order or app-download figures found anywhere, despite the effectiveness awards

## Why it works / why it won
1. **Perfect interface fit:** the delivery tracker already means "something you want is coming"; the trophy is just the most wanted order ever, so no explanation is needed.
2. **It uses the brand's least glamorous asset.** A push notification is the most ignored, most resented format in mobile; Washington's jury rewarded turning it into the night's emotional moment.
3. **The fear-to-joy flip doubles the content.** Both the "I've been hacked" posts and the "I'm crying" posts spread, and the second resolves the first in public.
4. **Rights plus speed:** as official partner, PedidosYa could play with the team and the trophy; the build was light enough to ship between the final whistle and take-off.
5. **It's the end of a story the brand started,** "what's your *pedido*?", so the activation is coherent with the platform rather than a one-off.

## Risks & weaknesses
- **Scam-like by design:** an unexpected order alert is a classic phishing pattern, sent in a month of World Cup scam warnings. It worked because the payoff was instant and benign; a delay or bug would have looked like a breach.
- **Push permissions stretched** from transactional to promotional use; app-store and data-protection rules vary by market, and no regulator response was found here.
- **Event risk:** a defeat, delayed flight or diverted route would have broken the tracker live in front of millions.
- **Evidence gap** between the effectiveness awards and any published business outcome, plus a network overlap on the Creative Data jury.

## Steal this
- **Find the national "arrival"** (a team plane, a rescued animal, a returning astronaut) and deliver it through the screen people already watch for arrivals.
- **Change one variable in a familiar interface.** Keep the push, the map and the ETA exactly as they are; swap only the cargo and the rider's name.
- **Build the light way:** public live data, a no-code bridge, an existing tracker. Speed is the creative advantage when the moment lasts a day.
- **Plan the second beat:** design for the misunderstanding (alarm) and the reveal (joy), because people post both.
- **Set it up earlier:** a pre-event platform ("what's your order?") makes the stunt the punchline of a campaign, not a hijack.

## Brainstorm prompts
- What is everyone in your client's market waiting for this year, and does it physically travel?
- Which screen in your client's product means "it's coming"? What else could it carry for one day?
- What public live feed (flight, ship, weather, train, satellite) could drive that screen without a new build?
- How do you get the surprise without tripping fraud alarms, e.g. a preview, a safe sender, a follow-up within seconds?

## Related
- Similar mechanic: Live Context · News Timing · Repurposed Infrastructure
- Pattern across cases:
  - **Product interface as the medium:** [SOS POS (Bloqueo de Emergencia)](https://the-work-works.vercel.app/cases/2025-bcp-sos-pos.html) (POS terminals as an emergency bank channel), [Price Packs](https://the-work-works.vercel.app/cases/2024-penny-price-packs.html) (the price label as the message), [The Subconscious Order](https://the-work-works.vercel.app/cases/2023-hungerstation-the-subconscious-order.html) (a delivery app's ordering UI).
  - **Delivery apps and ordering as a format:** [Build Your Own Super Bowl Commercial](https://the-work-works.vercel.app/cases/2026-uber-eats-build-your-own-super-bowl-commercial.html) (order your own ad like food), [Self-Love Bouquet](https://the-work-works.vercel.app/cases/2023-doordash-self-love-bouquet.html) (GUT Los Angeles).
  - **Real-time tracking as entertainment:** [Tracking Bad Bunny](https://the-work-works.vercel.app/cases/2024-rimas-tracking-bad-bunny.html) (finding an album on Street View).
  - **GUT network, same year and jury:** [The Artois Probability](https://the-work-works.vercel.app/cases/2023-stella-artois-the-artois-probability.html) (Creative Data GP 2023), [Field Barcode (Cupom em Campo / Código em Campo)](https://the-work-works.vercel.app/cases/2025-mercado-livre-field-barcode.html) (GUT São Paulo).
  - **Sport moments:** [Haaland Payback Time](https://the-work-works.vercel.app/cases/2024-clash-of-clans-haaland-payback-time.html), [Runner 321](https://the-work-works.vercel.app/cases/2022-adidas-runner-321.html).
- Precedents: flight-tracker spikes for famous flights (the Queen's coffin flight, 4.79M on Flightradar24, Guinness 2022); brand "order tracking" stunts for parcels and pizzas; PedidosYa and GUT's own "Mi Pedido" (Nov 2022).
- See also: [FIFA 23 x Ted Lasso](https://the-work-works.vercel.app/cases/2022-ea-sports-fifa-23-x-ted-lasso.html) (World Cup-year football marketing)

## Tags
`problem/crowded-conversation`, `problem/sameness`, `problem/short-attention-window`, `mechanic/product-as-media`, `mechanic/live-context`, `mechanic/news-timing`, `mechanic/repurposed-infrastructure`, `objective/awareness`, `objective/reposition`, `channel/app`, `channel/social`, `channel/earned-media`, `craft/creative-technology`, `craft/copywriting`, `craft/case-film`, `tone/humor`, `tone/emotional`, `topic/sport-fandom`, `industry/delivery-apps`, `audience/fans`, `audience/general`, `region/latam`, `budget/low`, `award/grand-prix`

_Analyst confidence: medium. Draft analysis; results are labelled claimed or verified._
