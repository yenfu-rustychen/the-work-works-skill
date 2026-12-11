# Cinder

**Cinder** · The Barbarian Group · USA · 2010  
Full case page (with the film and images): https://the-work-works.vercel.app/cases/2010-the-barbarian-group-cinder.html

## Lions and other awards
- Cannes Lions 2013, Innovation, A01/051 (entry 00070; product 'Software Technology'; no advertiser listed): **Grand Prix**
- One Show 2014, Intellectual Property & Products: Software, Services, Programs & Platforms (Annual ID 141198P): **Gold Pencil**

## Idea DNA
| | |
|---|---|
| In seven words | An agency gives away its creative engine. |
| Category tension | Agencies sell ideas, but by 2013 the best interactive work depended on engineering that agencies usually rented. Owning tools looked like a competitive secret; giving them away looked like throwing away the edge. |
| Human truth | Makers adopt the tools other makers use and improve; credit and reputation in a craft community flow to whoever shares, not whoever hoards. |
| Move | Release the in-house C++ framework under a permissive BSD licence, let rivals, studios, tech firms and universities build on it, then enter the platform itself, with no client, as the innovation. |
| Twist | The agency's 'work' is other people's work: the entry film is a montage of installations by many studios, and the jury rewarded the infrastructure under them, not a campaign. |
| Conversion | Talent magnet and reputation for The Barbarian Group as a technology-led agency; industry-standard status for its tool; no direct revenue. |
| Formula | If your capability is the thing others need to do great work, open it up, become the standard they build on, and let their output prove your value. |
| Reuse when | The brand or agency has a genuinely reusable internal tool, dataset or method; Its value grows with users (network effects, contributions, standards); Reputation, hiring or ecosystem position matter more than licence income |
| Avoid when | The tool is the main revenue or margin source; There is no budget for maintainers after launch (open source needs stewards); The 'community' would be a press-release claim rather than real contributors |

## Snapshot
The Barbarian Group (TBG), the Boston-born digital agency behind Burger King's 'Subservient Chicken', built Cinder from about 2007 as a fast C++ framework so its creative coders, notably Robert Hodgin, could make installations and visualisers that Processing couldn't run fast enough. Its author, Andrew Bell, persuaded TBG to release it as open source in April 2010 under a BSD licence that also allows closed commercial use. By 2013 it was used by studios and agencies including R/GA, Wieden+Kennedy and Ogilvy, by tech companies (the entry says Microsoft, Intel and Leap Motion shipped hardware with Cinder support), and in museum-grade work such as Bloom's Planetary. Cannes launched the Innovation Lions in 2013 with live presentations to the jury; TBG entered Cinder under its own name, product "software technology", no advertiser. David Droga's jury gave it the Grand Prix, one of four winners from 270 entries. The library is still maintained in 2026, but by a very small core.

## Context
- **The agency:** The Barbarian Group was founded in 2001 in Boston by Benjamin Palmer with Keith Butters, Rick Webb and others. 'Subservient Chicken' (2004, with Crispin Porter + Bogusky for Burger King) made its name and its first Cannes Gold. In December 2009 Korea's Cheil Worldwide (Samsung group) bought a stake (47% at first, per Digiday), later rising to 100% by 2014; HQ moved to New York. At its peak TBG had about 160 staff across three offices; the Boston office closed in 2012 (Digiday).
- **The tool's origin:** Bell had worked in film and commercial VFX (Method Studio) and on Nike+ visuals; with Hai Nguyen, a friend since high school, he had built C++ libraries for VFX. At TBG, Robert Hodgin knew Processing but not C++, and client work needed code that could be optimised for delivery, so Cinder was a "business necessity" (Bell, dentsu-ho, 2016). Bell returned to TBG on condition he could work full time on open-sourcing it.
- **The field in 2010–13:** creative coding was split between Processing (Java, easy, slower) and openFrameworks (C++, open source since 2005, artist-led). Cinder offered C++ speed with a more polished, platform-native design (Wikipedia; CDM). Kinect (2010) and Leap Motion (2012–13) made depth and gesture input a hot area for brand installations.
- **The award:** Cannes introduced the **Innovation Lions** in 2013 for technology that could change the industry, judged partly by live pitches: 270 entries, 25 shortlisted, presentations in an open jury room.

## Brief / Business problem
There was no client brief. TBG's problem was its own: a 2000s web-campaign agency had to prove it could lead in physical, real-time and device-based work, attract engineers who would otherwise go to tech companies, and stand out inside a holding company (Cheil) that had just bought it. Keeping Cinder private would have given a short-term edge; releasing it made TBG's engineering visible to everyone who needed it. Bell's 2010 framing: "TBG has turned control of Cinder over to the larger world of open source" (CDM). The entry film states the strategic claim directly: the ad industry "not just responding to, but actually leading tech innovation."

## Insight
**In creative technology, the reputation goes to whoever owns the standard, not whoever owns the secret.** Studios choose tools their peers use and improve; every installation built in Cinder by another company was free proof of TBG's engineering. The sharper insight is about awards: by 2013 so many Cyber and Mobile entries were built on Cinder (Droga's point, via Horizont) that the jury could see TBG's work inside other people's winners. An open tool turns competitors' successes into your case film.

## The idea
**Cinder:** a free, BSD-licensed C++ library for creative coding, given away by the agency that built it and entered at Cannes as the innovation in itself.

## Mechanic
- **Open Model:** the agency releases its internal playbook (code) so anyone can copy and extend it, and positions itself as the hub and standard-setter rather than the only user.
- **Utility:** the output is a tool people use daily (installations, apps, visualisers, research), not a message.

## Execution
| When | What | Who |
| c. 2007–09 | In-house C++ framework for TBG client work: iTunes visualisers (Hodgin's Magnetosphere), an Esquire augmented-reality cover, installations (CDM) | Andrew Bell, Hai Nguyen, Robert Hodgin; TBG |
| Nov 2009 – Apr 2010 | GitHub organisation (Nov 2009) and repo (21 Apr 2010) created; v0.8.0 tagged 27 Apr | TBG |
| 29 Apr 2010 | Public launch of libcinder.org under the BSD licence (CDM) | Bell |
| 2010–13 | Releases up to v0.8.4 (May 2012) and v0.8.5; forums, docs, samples; adoption by studios and universities; Planetary (Bloom, 2011) built on it | TBG; community |
| Jun 2013 | Shortlisted (25 of 270) for the first Innovation Lions; live presentation to the jury and delegates; Grand Prix | TBG; jury president David Droga |
| Aug 2013 | Cooper Hewitt acquires Planetary's source code (written in Cinder) | Bloom; Cooper Hewitt |
| 2014–2026 | One Show Gold (2014); v0.8.6 (2014), v0.9.0 (2015) onwards; stewardship passes to Bell (later Rare Volume, from 2016), Nguyen, Rich Eakin and Paul Houx; v0.9.3 (Nov 2025) | Cinder community |

## Craft notes
- **Library design:** C++ speed with a clean, consistent API and native platform libraries (Mac, Windows, iOS, later Linux and UWP), aimed at professionals rather than beginners (TNW 2012 recommends Processing for newcomers). The design choice is the product.
- **Licence as strategy:** BSD rather than GPL let agencies and brands ship closed commercial work on it, which is why rival agencies could adopt it without legal friction.
- **The entry film (1:56):** a fast montage of installations by many studios, a logo wall of users, then the line about competing on creative and cooperating on technology. It argues by ecosystem, not by a single project. It also never says which project was whose, which flatters the platform but blurs authorship.
- **The live pitch:** the Innovation Lions asked entrants to present in person; a working tool with a visible community suited that format better than a case film alone (Droga said the live format greatly improved the decision, per Horizont).
- **Credits:** original author and lead architect Andrew Bell; co-author Hai Nguyen; early collaborator Robert Hodgin; TBG co-founders Benjamin Palmer and Keith Butters as agency leaders at the time.

## Results
*Claimed (entry film and entry text):* a "huge global community" contributing code and documentation; use by agencies, design, tech and VFX companies and universities; hardware from Microsoft, Intel and Leap Motion shipped with Cinder support; "well over 30" formal code contributors at submission.
*Read critically:*
- **Longevity is real:** the project is still live 13 years after the award (v0.9.3 in November 2025; commits in March 2026; 5,550 GitHub stars, 964 forks, 122 listed contributors). Few award-winning "innovations" from 2013 still exist.
- **But the community is thin at the core:** Bell (4,029 commits) and Rich Eakin (1,998) dominate; the next contributor has 235. Releases slowed to one every three to five years after 2017. It is a well-kept niche tool, not a growing platform.
- **Logo wall ≠ adoption data:** the users shown in the film are not quantified, and "shipped with Cinder support" for Microsoft, Intel and Leap describes SDK samples or plug-ins, not products built on Cinder. This analysis couldn't check those claims independently.
- **Commercial value to the agency is unproven:** Digiday (2016) reports Cinder was hard to monetise; TBG's revenue was about USD 22.8M in 2015, its founders had all left by 2016, and it later traded as 'Barbarian' inside Cheil's network. The GP boosted reputation, not a business line. (Digiday also misdates Cinder's creation to 2013.)
- **Third-party proof exists:** Planetary, built in Cinder, entered the Cooper Hewitt collection in 2013, the museum's first acquisition of code.
*Awards verified:* **Grand Prix, Innovation (A01/051)**, official Cannes Lions 2013 Innovation winners list (checked 2026-11-23), 1 Lion in all, the first Innovation GP. The list shows 4 winners in total: Cinder plus three Innovation Lions (YotaPhone, Thunderclap, Getin Noble Bank's display card). **One Show 2014 Gold Pencil** (opened on oneclub.org).
*Jury note:* jury president **David Droga** (Droga5, then independent). No link to Cheil or TBG found. The open-jury, live-pitch format makes this one of the more transparent Grand Prix decisions of the year.

**Claimed (by the brand or agency):**
- A 'huge global community' contributing code, fixes and docs; used by ad, design, tech and VFX companies (logos shown include Wieden+Kennedy, R/GA, Ogilvy, Pentagram, Microsoft, Intel, Google, Industrial Light & Magic); taught in universities (entry film)
- New hardware from Microsoft, Intel and Leap Motion shipped with Cinder support built in (entry film)
- 'Well over 30' formal code contributors on GitHub at submission (entry text, via secondary source)

**Verified (independent sources):**
- Still alive 13 years after the Lion: GitHub cinder/Cinder has 5,550 stars, 964 forks and 122 listed contributors; latest release v0.9.3 (2 Nov 2025); last commit 20 Mar 2026 (GitHub API, checked 23 Nov 2026). Releases slowed sharply after 2017 (v0.9.1 2017, v0.9.2 2020, v0.9.3 2025)
- Commit history is concentrated: Andrew Bell 4,029 commits and Rich Eakin 1,998; the next contributor has 235 (GitHub API). 'Community' in practice means two core maintainers plus a long tail
- Independent cultural proof: Bloom's Planetary iPad app, written in C++ with Cinder, became the first code acquired by Cooper Hewitt, Smithsonian Design Museum (Cooper Hewitt blog, 26 Aug 2013; TechCrunch, 27 Aug)
- Licence: 2-clause BSD, allowing closed commercial use (libcinder.org; CDM 2010)
- No revenue model: Digiday (Aug 2016) says the agency found Cinder hard to monetise as open source; the agency's revenue was about USD 22.8M in 2015 (Ad Age DataCenter, via Digiday)

## Why it works / why it won
1. **It rewarded infrastructure, which the new category was invented for:** in its first year the Innovation jury could set the bar, and they chose a tool many other entries already depended on.
2. **Generosity is the proof:** by giving the code away, TBG let competitors' projects demonstrate its quality, a stronger claim than any self-made demo.
3. **It reframed what an agency can make:** a reusable product, not a campaign, which was exactly the argument Cannes wanted the new Lion to make ("leading tech innovation").
4. **It was real and checkable:** public code, a visible community and live use; a jury could verify it in the room.
5. **It has lasted:** maintained for 16 years after release, it passes the test most innovation winners fail.

## Risks & weaknesses
- **Self-entry with no client:** the agency both made and entered the work, a template for agencies awarding their own R&D; it blurs the line between creativity for brands and self-promotion.
- **Borrowed showreel:** the film's montage features other studios' projects without credits, so the jury saw the ecosystem's work under one agency's name.
- **Maintainer dependency:** two people carry most of the code; open-source tools without funded stewards slow down or die.
- **No business model:** reputation gains didn't stop the agency's later turmoil (Digiday, 2016); the case doesn't show what Cinder earned TBG.

## Steal this
- **Open the tool, keep the talent:** release the capability, and the people who built it become the most valuable hires in the market.
- **Let competitors' work be your proof:** a standard others build on turns their successes into your credentials.
- **Choose a licence that removes friction for commercial users** if you want industry adoption.
- **Fund stewardship from day one:** decide who maintains the thing in year five.
- **Enter the infrastructure, not just the output,** when your contribution sits underneath other people's wins.

## Brainstorm prompts
- What internal tool, dataset or method does your client or agency use that others in the industry would pay to have?
- Who would build on it if it were free, and what would their best project look like in your case film?
- What licence and governance would make rivals comfortable adopting it?
- Who will still be maintaining it in five years, and how is that funded?

## Related
- Similar mechanic: Open Model · Utility
- Pattern across cases:
  - **Giving away the tool or the code:** [Cardboard](https://the-work-works.vercel.app/cases/2014-google-cardboard.html) (open VR viewer specs), [Creatability](https://the-work-works.vercel.app/cases/2018-google-creatability.html) (accessible creative-coding experiments with code released), [Project Daniel: 3D Printing Prosthetic Arms for Children of War-Torn Sudan](https://the-work-works.vercel.app/cases/2014-not-impossible-labs-project-daniel.html) (open 3D-printed arm).
  - **Infrastructure as the innovation:** [3 Words to Address the World](https://the-work-works.vercel.app/cases/2013-what3words-three-words-to-address-the-world.html) (a global addressing system).
  - **Same 2013 festival, the opposite end of tech:** [TXTBKS (Smart Textbooks)](https://the-work-works.vercel.app/cases/2012-smart-communications-txtbks.html) (Mobile GP for SMS on old phones).
- Precedents: Processing (Casey Reas and Ben Fry, 2001); openFrameworks (Zachary Lieberman, Theo Watson, Arturo Castro, from 2005); agency tools later open-sourced by others.
- See also: [Åland Index / Baltic Sea Project](https://the-work-works.vercel.app/cases/2016-bank-of-aland-aland-index.html) (a brand opening its method so others adopt it)

## Tags
`problem/reinvention`, `problem/invisible`, `mechanic/open-model`, `mechanic/utility`, `objective/thought-leadership`, `objective/reposition`, `channel/product`, `channel/digital-experience`, `craft/creative-technology`, `craft/case-film`, `tone/serious`, `topic/design-craft`, `industry/tech`, `industry/media-marketing`, `audience/marketing-industry`, `audience/b2b`, `region/global`, `budget/mid`, `award/grand-prix`

_Analyst confidence: medium-high. Draft analysis; results are labelled claimed or verified._
