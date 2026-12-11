# Speaking in Color

**Sherwin-Williams** · Wunderman Thompson Minneapolis · USA · 2022  
Full case page (with the film and images): https://the-work-works.vercel.app/cases/2022-sherwin-williams-speaking-in-color.html

## Lions and other awards
- Cannes Lions 2022, Creative B2B (B02/020; LoveTheWork: Products, entry 625018): **Grand Prix**
- Cannes Lions 2022, Creative B2B (B06/006; a second entry, LoveTheWork 625130): **Silver**
- Cannes Lions 2022, Digital Craft (C03/013; LoveTheWork: Data & AI, entry 620252): **Bronze**
- Cannes Lions 2022, Innovation (LoveTheWork entry 624684): **Shortlist**

## Idea DNA
| | |
|---|---|
| In seven words | Describe a feeling; get its paint colour. |
| Category tension | Coil-coating colour is sold by code and chip (50,000+ formulations, about 200 shown to an architect), but architects choose colour by memory and mood. The catalogue speaks numbers; the buyer speaks metaphors. |
| Human truth | Everyone carries colours in their head they can't name. 'Caribbean ocean' is exact to the person saying it and useless on a spec sheet. |
| Move | Build a translator: say an image, place or memory; the tool turns the words into an image search, extracts a palette from millions of pictures, and lets you refine it in plain speech ('too blue', 'more mossy') until it lands on a code the factory can make. |
| Twist | A B2B industrial coatings supplier, the least glamorous part of a building, offers the most emotional colour experience in the category, and keeps every phrase as data about what colours mean to people. |
| Conversion | A bespoke colour becomes a specifiable code, which is what coil-coatings sells; the data set is pitched as trend intelligence. No sales or usage data published. |
| Formula | When your buyers think in feelings but your product is sold in codes, build the translator from their words to your spec, and keep what they say as data. |
| Reuse when | The product is configured from a huge technical range (colours, fabrics, flavours, sounds) the buyer can't navigate; Buyers are professionals who already describe what they want in metaphors; The brand can actually make any output the tool produces |
| Avoid when | The output can't be manufactured or ordered (the tool becomes a toy); Nobody will maintain the tool after the awards; The 'data set' claim matters more to the case film than to the client's business |

## Snapshot
Sherwin-Williams Coil Coatings makes the factory-applied paint on architectural metal (roofs, cladding, panels). It says it can match any colour from a set of 50,000+, but architects pick colour from chips, catalogues or a colour technician, which the agency called "underwhelming" for such an emotional decision. After three years of colour experiences at the American Institute of Architects (AIA) conference, Color Mixology (2019) and Thinking in Color (2019, a brainwave headset that turned an architect's mind into a colour), Wunderman Thompson Minneapolis built **Speaking in Color**: a React web app that takes a spoken or typed phrase, runs an image search, uses a version of Google's Vision AI to rank the dominant colours, and translates follow-up requests like "make it dimmer" or "more like the 1980s" into RGB adjustments. Every phrase is kept, building what the agency calls the world's largest colour attribution data set. It launched digitally in April 2022 to a small group of customers and won the **first Creative B2B Grand Prix** at Cannes in June 2022, plus a Silver and a Digital Craft Bronze. No usage figures were published, and the campaign URL is now a parked domain.

## Context
- **The brand:** Sherwin-Williams (Cleveland, Ohio) is one of the world's largest paint and coatings makers. Its Coil Coatings unit (Fluropon and other lines) supplies the paint factory-applied to metal coil that becomes roofing, wall panels and trim. The buyer is a manufacturer, but the colour is usually specified by the architect, so the brand markets to architects it doesn't sell to directly.
- **The platform:** Wunderman Thompson Minneapolis had run a three-year programme of AIA conference experiences: **Color Mixology** (2019), where architects mixed new colours that became the Fluropon Architect Series, and **Thinking in Color** (2019), where EEG headsets read alpha, beta, gamma and theta waves and turned them into a colour field on a big screen (2,000+ participants and a 12-colour architect series, per the agency). Speaking in Color is the scalable, online version of the same promise: your colour, from inside your head.
- **The moment:** 2022 was the first year of the Creative B2B Lions, backed by LinkedIn's B2B Institute, which argued that B2B brand-building was under-creative. Voice recognition and natural-language processing had matured enough to build this without a research lab (Creative Moment interview with Bonner and Korsten). Generative image AI (DALL-E 2 was announced in April 2022) was arriving at the same time but is not used here: the tool searches real images.
- **The agency:** Wunderman Thompson (WPP), global CCOs Daniel Bonner and Bas Korsten; the work came from the Minneapolis office with the network's Creative Data Group led by Jason Carmel. Wunderman Thompson merged into VML in 2024, which is why VML now lists the case.

## Brief / Business problem
- **No formal brief:** after three years of experiences, the client simply asked "what's next?" (Creative Moment). The idea dated from a 2018 phone call.
- **The problem the entry states:** colour selection runs through chips, online catalogues or a technician, while the decision is emotional; "red" means crimson to one person and apple red to another (entry text).
- **Client voice:** Christian Zimprich, marketing manager, Sherwin-Williams Coil Coatings, on B2B creativity: results are not always easy to see, so you have to commit for the long term and keep faith (Reason Why, paraphrased from Spanish). He called the tool an evolution of the brand's earlier work helping architects play with colour (secondary source of the entry).

## Insight
**People describe colour in stories, and stories can be searched.** The internet already holds millions of pictures of "Snow Canyon, Utah" or "sparkling champagne at sunset", so the average colour of those pictures is a fair guess at what a person means. The sharper commercial point: in coil coatings, the hard step isn't making the colour, it's getting the architect to articulate it. Removing that friction is the service.

## The idea
**Speaking in Color:** a voice-activated AI colour system that turns any inspiration into a specifiable paint colour.

## Mechanic
- Utility: a working tool for the buyer's real task (colour selection), not an ad about the brand's colour expertise.
- **Data-driven product:** the output (palette, refinements) comes from image analysis, and every request feeds a data set of what words mean in colour.
- **Words-to-spec translation (proposed new mechanic):** the tool converts subjective language ("moodier", "more 80s") into the technical unit the product is sold in (RGB/hex and a formulation).
- **Conversation as interface:** iteration by speech ("not as bright", "make it pop") rather than sliders, so the architect stays in the language of the brief.

## Execution
| Element | What it is | Role |
| **Web app** (Apr 2022, limited release) | React app; voice or typed input; third-party and proprietary code parse speech into parts of speech and query Google's custom search; a version of Google's Vision AI ranks dominant colours; custom algorithm turns modifiers into RGB changes (entry text). | The product. |
| **Output screen** | Final colour with name (the user's phrase), hex code and colour harmonies (monochromatic, analogous, complementary, tetradic, triadic). | Makes the result specifiable. |
| **Access tiers** | Public web version open to anyone; fuller version limited to architects under contract and the coil-coatings business (Voicebot.ai, Cool Hunting). | Keeps the B2B focus. |
| **Colour data set** | Every phrase and refinement stored to map cultural and geographic meanings of colour (case film; Jason Carmel). | Trend intelligence for the client. |
| **Case film** | Architects on camera speaking into the tool; 2:13. | Award proof; no results slide. |
| **Planned roll-out** | Integrated campaign to the full architect audience in early 2023 (entry, via secondary source). | Not confirmed as delivered. |

## Craft notes
- **Casting real-sounding architects** (credited as such in the film's grid of faces) speaking unscripted-feeling lines ("Yeah, that's it", "I love it. That's perfect") sells the ease better than any feature list.
- **The refinement vocabulary is the craft:** the case film's word cloud ("more misty", "earthier", "punchier", "more translucent", "more 80s") shows the team modelled how people actually talk about colour, which the agency named as the hardest technical problem (metaphor and unstructured language).
- **Interface design:** dark UI, a sound-wave mic motif and full-bleed colour fields keep the colour as the hero; the result screen gives a code and harmonies, which is what turns an experience into a specification.
- **Credits (case description):** CCOs Daniel Bonner, Bas Korsten; President Karyn Rockwell; ECD EJ McNulty; GCD Brett Knutson; CD Kristine Baumgardner; AD Chris Kurtz; Group Strategy Director Elisa Becker; Creative Data Group: Jason Carmel, Cole Peterson, Shawn Herron, Matt Gilmore, data scientists Ilinca Barsan and Caro Buck; VP Integrated Production Craig Jelniker; editor Alisia Perez; developer Curtis Steele.

## Results
*Claimed:* a voice-led AI colour system and "the largest data set of colour attribution in the world"; the experience "transcended" B2B and was being rebuilt for Sherwin-Williams' consumer paint stores (case description).
*Read critically:*
- **No results at all.** The case film and entry text give no users, palettes, colour orders, specifications or sales. Results carried 20% of the Creative B2B score (Reason Why), and the jury awarded the GP on idea, strategy and experience.
- **Early-stage launch:** a digital launch in April 2022 to a small group of customers, about two months before Cannes; the full architect roll-out was planned for early 2023 (entry, via secondary source). This analysis found no coverage of that roll-out.
- **The data-set claim is a projection:** "largest data set of colour attribution" is described as being built, not built, and no size was ever given.
- **The tool is gone from its address:** speakingincolor.app now serves a GoDaddy parking page (12 Nov 2026).
- **The retail hand-over is unproven:** Sherwin-Williams launched an AI consumer app, Color Expert, in May 2024 (Coatings World), but it works from room photos, not speech, and nothing links it publicly to this project.
*Awards (official 2022 winners lists, Reason Why mirror, matched by entry title 'SPEAKING IN COLOR', verified 12 Nov 2026; 3 Lions in all, including the GP):* **Grand Prix**, Creative B2B (B02/020); **Silver**, Creative B2B (B06/006, a second entry); **Bronze**, Digital Craft (C03/013, Data & AI per LoveTheWork); **shortlist**, Innovation (LoveTheWork). The GP is also confirmed by canneslions.com and Contagious. Not in any other 2022 list this analysis checked. No D&AD, One Show or Clio wins found.
*Jury note:* Paul Hirsch (Doremus, Omnicom; Havas before 2019) has no WPP link in the five years before judging; Digital Craft was chaired by Luciana Haguiara (Media.Monks), also outside WPP. His public reasoning was strategy and audience understanding, and a prediction that the work would be "adopted by B2C" (Contagious): a forecast, not a result.

**Claimed (by the brand or agency):**
- Creates 'the largest data set of color attribution in the world' from what users say (case film; Jason Carmel, Wunderman Thompson, in Voicebot.ai)
- Its experience 'transcended the B2B segment' and was being re-engineered for Sherwin-Williams' consumer retail stores (case description, Campaign Unpacked upload)
- No usage figures (users, palettes created, colours ordered, sales) in the case film or any coverage found

**Verified (independent sources):**
- A working React web app existed in 2022 (demonstrated in the case film; described by Contagious, Cool Hunting and Voicebot.ai); the fuller version was limited to architects and Sherwin-Williams' coil-coatings business
- speakingincolor.app, the URL on the end card, redirects to a GoDaddy parking lander (checked 12 Nov 2026): the tool is no longer live at its campaign address
- Sherwin-Williams did launch an AI consumer colour app, Color Expert, in May 2024 (Coatings World); it detects colours in a room photo and is not described as voice-led, so the claimed hand-over to retail cannot be confirmed

## Why it works / why it won
1. **It answers the category's real friction.** In coil coatings the factory can make almost any colour; what fails is translating an architect's idea into a code. The tool attacks that step directly.
2. **It flatters the professional.** Architects are treated as visionaries with colours in their heads, not customers browsing a catalogue, which is the emotional promise B2B rarely makes.
3. **A platform with a lineage:** Color Mixology and Thinking in Color earned the brand the right to be "the colour experience company" for architects; Speaking in Color is the scalable version, which made it credible to a jury.
4. **Perfect timing for a new category:** the first Creative B2B jury wanted a flagship that looked like consumer-grade creativity; this was beautiful, explainable in one sentence and plainly B2B.
5. **Search as a creative engine:** using the world's images as the colour reference is simple, cheap relative to custom AI, and makes every odd phrase work.

## Risks & weaknesses
- **Award-first timing:** two months between a limited launch and a Grand Prix, no results, and a site now parked. The case reads as a prototype judged as a product.
- **Accuracy gap:** an average colour of web images is not a coating. Screen colour (RGB) differs from a cured metal finish, and the film doesn't show the hand-off to a physical sample or order.
- **Data claims without data:** the "largest data set" line sounds like a business asset but has no published size, use or owner.
- **Dependency on third-party platforms:** Google search and Vision APIs change terms and pricing; a tool built on them needs maintenance the brand may not fund once the awards are won.

## Steal this
- **Translate the buyer's language into your spec.** Find where customers describe what they want in feelings while you sell in codes, and build the translator.
- **Let the world's content be your reference library:** search results are a free, endlessly varied data set for tools of taste.
- **Make the professional the hero of the interface,** not the product range; the catalogue is hidden until the end.
- **Build on a platform of experiences:** each year's activation should earn the next, more scalable idea.
- **Ship it beyond the award window:** if you claim a data set or a retail future, publish a number or a launch.

## Brainstorm prompts
- Where do your client's customers describe what they want in metaphors your catalogue can't answer?
- What public data set (images, sounds, recipes, maps) could turn those metaphors into a spec?
- What would the output screen need to show for a professional to act on it the same day?
- What would you publish six months after launch to prove people kept using it?

## Related
- Similar mechanic: Utility · proposed "Words to Spec" (see report)
- Pattern across cases:
  - **B2B work that behaves like consumer creativity:** [Spreadbeats](https://the-work-works.vercel.app/cases/2024-spotify-spreadbeats.html) (a music video in a media plan for planners), [Magnetic Stories](https://the-work-works.vercel.app/cases/2024-siemens-healthineers-magnetic-stories.html) (audiobooks timed to MRI sounds), [The Faroe Islands Space Program](https://the-work-works.vercel.app/cases/2025-skf-the-faroe-islands-space-program.html).
  - **Agency-built AI and data tools as the idea:** [Voice 2 Diabetes](https://the-work-works.vercel.app/cases/2023-klick-voice-2-diabetes.html) (voice as data, built by an agency lab), [Shah Rukh Khan-My-Ad](https://the-work-works.vercel.app/cases/2021-cadbury-shah-rukh-khan-my-ad.html) (machine-learning personalisation; Creative Data Gold the same year).
  - **Cannes 2022 Grand Prix neighbours:** [Hope Reef (Sheba Hope Grows)](https://the-work-works.vercel.app/cases/2021-mars-hope-reef.html) (Media and Industry Craft GPs), [Long Live the Prince](https://the-work-works.vercel.app/cases/2021-kiyan-prince-foundation-long-live-the-prince.html) (Titanium GP).
- Precedents: Color Mixology and Thinking in Color (Wunderman Thompson for Sherwin-Williams, 2019); the brand's later consumer AI app Color Expert (May 2024), which matches colours from room photos.
- See also: [Where to Settle](https://the-work-works.vercel.app/cases/2022-mastercard-where-to-settle.html) (a data tool that answers a practical question)

## Tags
`problem/boring-category`, `problem/sameness`, `mechanic/utility`, `mechanic/data-driven`, `objective/thought-leadership`, `objective/trust`, `channel/digital-experience`, `channel/data-platform`, `craft/creative-technology`, `craft/data`, `craft/service-design`, `craft/case-film`, `tone/poetic`, `topic/ai`, `topic/design-craft`, `industry/construction`, `audience/b2b`, `region/north-america`, `budget/mid`, `award/grand-prix`, `award/silver`, `award/bronze`

_Analyst confidence: medium. Draft analysis; results are labelled claimed or verified._
