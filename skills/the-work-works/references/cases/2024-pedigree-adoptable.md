# Adoptable

**Pedigree** · Colenso BBDO · New Zealand · 2024  
Full case page (with the film and images): https://the-work-works.vercel.app/cases/2024-pedigree-adoptable.html

> **Sensitivity:** AI-generated images of real shelter dogs: whether viewers were told, and how closely renders match the real animals, wasn't reported. Pedigree's own film notes 1 in 5 adopted dogs are returned, so fast adoption isn't lasting adoption.

## Lions and other awards
- Cannes Lions 2024, Outdoor (E07/090): **Grand Prix**
- Cannes Lions 2024, Direct (F07/143): **Gold**
- Cannes Lions 2024, Direct (B05/070): **Bronze**
- Cannes Lions 2024, Creative Business Transformation (B02/039): **Silver**
- Clio Awards 2025, Direct: OOH; Innovation: OOH: **Grand Clio ×2**

## Idea DNA
| | |
|---|---|
| In seven words | Every Pedigree ad stars an adoptable dog. |
| Category tension | Pet-food brands claim to love all dogs and fund adoption, but most of their media shows perfect model dogs selling kibble; purpose lives in a separate, smaller budget (Pedigree says about 25%). |
| Human truth | People fall for one specific dog, near them, not for a cause; and shelter photos (bad light, kennel bars, phone cameras) make good dogs look unadoptable. The photo, not the dog, is often the barrier. |
| Move | Build a 3D-plus-AI pipeline that turns a shelter worker's phone snaps into a studio-quality, poseable version of that exact dog, then cast it as the hero of Pedigree's ordinary product ads, geo-targeted near its shelter, with a QR code to its profile, swapped out the moment it's adopted. |
| Twist | No purpose campaign at all: the commercial ad and the adoption ad become the same ad, so 100% of media serves the cause without spending a cent more. |
| Conversion | Claimed: half the featured dogs adopted in two weeks, 6× profile traffic, adopters 12% more likely to adopt; a mandate to roll out globally. |
| Formula | Instead of running a purpose campaign beside your ads, give your ads' hero role to the people or animals you exist to help, and use technology to make them look as good as the casting you'd normally pay for. |
| Reuse when | The brand's ads always feature a hero that could be a real beneficiary (a dog, a person, a place, a product user); Technology can make real cases look as good as models without misrepresenting them; Media is digital and can be personalised and updated in real time |
| Avoid when | The rendering could mislead the real decision (adopters meeting a dog that looks different); Beneficiaries can't be removed or updated quickly once helped; It's a single test market with no rollout or reporting plan |

## Snapshot
Shelter dogs are photographed by volunteers on phones; ad dogs are cast, groomed and lit. Colenso BBDO and Nexus Studios built a pipeline that takes a few shelter snaps and renders that specific dog (shape, coat colour, markings, fur length) as a poseable, studio-quality asset, combining a rigged 3D base mesh with small diffusion models trained per dog. Those dogs replaced the model dogs in Pedigree's own product ads ("Make cleaning their teeth a treat") on digital billboards, street furniture, mall screens and mobile, each with the dog's name, distance and a QR code to its shelter profile, geo-targeted by proximity, parks and household size, and removed when adopted. It launched on 10 April 2024 in New Zealand, Pedigree's global test market. Within five weeks the brand claimed 6× profile traffic and half the featured dogs adopted in two weeks. It won one of two **Outdoor Grands Prix** at Cannes 2024. The first phase covered one breed (Chihuahuas), and no market beyond New Zealand has been documented.

## Context
- **The brand:** Pedigree (Mars Petcare). Adoption has been its purpose platform for over a decade, largely with Colenso BBDO in Auckland: the Pedigree Adoption Drive, "Doggelganger" (face-matching people to shelter dogs), the "Child Replacement Programme". In Brazil, AlmapBBDO's [Pedigree Caramelo](https://the-work-works.vercel.app/cases/2025-pedigree-caramelo.html) (Titanium 2025) gave the national mutt a pedigree; Pedigree Brazil also launched a separate AI adoption-matching tool (melhoramigo.ai).
- **The scale of the problem:** Mars's State of Pet Homelessness research puts about 12 million dogs in shelters worldwide and says photo quality affects time to adoption (Marketing Dive). Pedigree's own film says 1 in 5 adopted dogs are returned.
- **Why New Zealand:** Mars and the trade press call it Pedigree's global test market (Marketing Dive, Mediaweek); it is small and largely bought digitally, and Colenso has handled Pedigree adoption work there for over a decade.
- **The tech partner:** Nexus Studios (London), film and experience studio; Technical Director Vegard Myklebust led the pipeline.
- **The moment:** spring 2024, when generative AI in ads was mostly controversial (job losses, fakes). This was an AI story with an unarguable human job; Venturelli cited it as proof that generative AI doesn't replace creatives (CB News).

## Brief / Business problem
- **Problem:** purpose work was a side budget (about 25% of media, per the case film); the main ads used model dogs, which quietly contradicted the "every dog deserves a home" stance.
- **Role:** make every media dollar sell product and get dogs adopted, without a separate campaign.
- **Client voice:** Fabio Alings, Global Brand VP: "Adoptable is a transformational step for us at Pedigree." Mehgan Recker, Global Marketing Manager: "If we help shelter dogs be seen, we can help them be adopted" (Marketing Beat).
- **Agency voice:** Simon Vicars, Colenso CCO: every Pedigree ad worldwide "always features a dog in it" (Campaign Brief NZ). That observation is the whole brief.

## Insight
**The ad's hero dog is a missed adoption.** Pedigree pays to cast, groom and photograph dogs that already have homes, while dogs that need homes are shown in kennel snaps. The fix isn't a new ad; it's a different casting decision, made possible by technology.

## The idea
**Adoptable:** every Pedigree ad stars a real shelter dog near you.

## Mechanic
- Asset Donation: the brand gives its ads' hero role, and the media behind it, to the beneficiaries.
- **Data-driven targeting:** location, park proximity and household size decide which dog appears where, aiming at better matches and fewer returns.
- Live Context: the inventory updates in real time; adopted dogs leave rotation and new ones come in.
- System Redesign: purpose moves from a campaign into the brand's media production system.

## Execution
| Step / element | What it is | Role |
| **R&D (≈16 weeks)** | Nexus scoped one breed first (Chihuahuas); built a base mesh with blend shapes, colour masks and blendable fur; tested GANs, then trained small diffusion models per dog with ControlNets. Test dog "Pancake". | The enabler. |
| **Intake** | Shelter workers' amateur photos of each dog ("just a few original pictures", Marketing Beat). | Low-effort input for volunteers. |
| **Templates** | Pre-approved Pedigree product layouts (e.g. dental treats) with the dog's name, "Adoptable now", distance and QR code. | Keeps it a product ad. |
| **Media (from 10 Apr 2024)** | Digital billboards, street furniture, mall screens, mobile; Essence Mediacom and Hyper Media. | Reach. |
| **Targeting** | Near the dog's shelter; matched to parks and household size. | Relevance and fewer returns. |
| **Landing page** | Each dog's shelter profile. | Conversion. |
| **Rotation** | Dog swapped out when adopted. | Integrity. |

## Craft notes
- **Hybrid 3D + AI is the craft point:** 3D gives consistent anatomy and poses for any format; small per-dog diffusion models add fur and markings that 3D can't fake cheaply. Nexus says pure generative models weren't controllable enough for production.
- **The ad stays a Pedigree ad:** the copy still sells dental treats; the dog's name and distance are the only additions, so brand managers lose nothing.
- **The case film opens on industry irony:** "We're an industry obsessed with purpose" then "only 25% of our media spend goes to purpose-led work", speaking to the industry's own self-criticism.
- **Proof by "Tiny" and "Candy":** naming individual dogs with distances (2.4 km) makes the system feel personal in two seconds.

## Results
*Claimed (case film, Campaign Brief NZ, Nexus, Mars ANZ):* purpose-led media **100%** (from 25%); **6× shelter-site visits**; **50% of featured dogs adopted in two weeks**; adopters arriving via an Adoptable asset **12% more likely to adopt**; global rollout committed.
*Read critically:*
- **The number of dogs is never given,** so "50%" may be a handful of Chihuahuas; Mars ANZ adds they were "long-serving shelter dogs", which helps, but no count or baseline time-to-adoption is published.
- **Traffic isn't adoptions:** LBB's headline reported a "600% jump in dog adoptions"; the source figure is 6× shelter-site visits.
- **"100% purpose-led media"** describes the test market's digital media, not Pedigree's global spend.
- **No sales effect** reported, despite the CBT Silver.
- **Rollout unproven:** the "by 2026 every digital touchpoint" promise and the North America plan (May 2025) have no public evidence yet.
- **AI disclosure** to viewers wasn't reported; no criticism from welfare groups found, only scattered comments about AI replacing photographers.
*Awards (official PDF, verified myself):* **Outdoor Grand Prix** (E07/090); **Direct Gold** (F07/143) + **Bronze** (B05/070); **Creative Business Transformation Silver** (B02/039). Two other Pedigree Lions that year (Audio & Radio, Entertainment) belong to a different entry (BBDO New York's "Tail Orchestra").
*Jury note:* Venturelli praised a big brand's commitment. AMV BBDO's Andre Sallowicz, a former Colenso partner of Simon Vicars who worked on earlier Pedigree work, sat on the Outdoor jury.

**Claimed (by the brand or agency):**
- Case film: purpose-led media from 'only 25%' of spend to '100% purpose-led media investment'; 6× more shelter-site visits; 50% of featured dogs adopted in the first 2 weeks; 'by 2026 all our digital touchpoints will be Adoptable'
- Campaign Brief NZ / Nexus: visitors arriving via an Adoptable asset 12% more likely to adopt; Mars committed to a global rollout
- Mars ANZ (Anthony Dean, May 2025): 'long-serving shelter dogs'; 50% of the dogs created were adopted in the first two weeks; 100% of media purpose-led; North America next
- LBB headline: a '600% jump in dog adoptions' (a misreading of 6× site traffic)

**Verified (independent sources):**
- How it works (Nexus Studios): first phase limited to one breed (Chihuahuas); a 3D base mesh with blend shapes for head shape, age, ears, fitness and tail length; painted colour masks with a procedural material; blendable long and short fur grooms; real-time renders refined by small custom diffusion models trained per dog plus ControlNets (after GAN tests proved unworkable)
- Ads ran on pre-approved Pedigree templates with QR codes; geo-targeted by proximity, parks and household size; a dog is removed from rotation once adopted (Mediaweek, Campaign Brief)
- Not reported anywhere: number of dogs featured, shelters, media spend, any sales effect, whether ads disclosed AI-rendered imagery, or any market launched after New Zealand

## Why it works / why it won
1. **Purpose costs nothing extra:** it changes who appears in ads the brand was buying anyway, which answers the usual objection to purpose budgets.
2. **Specific beats general:** a named dog 2.4 km away is an action; "adopt a shelter dog" is a sentiment.
3. **Technology removes the real barrier,** bad photos, rather than adding spectacle; the AI is invisible in the output.
4. **The system self-updates,** so the ad can never promote a dog that's already gone, which protects trust.
5. **It answers the industry's own critique of purpose-led work,** and proposes a fix any brand with a hero image could copy.

## Risks & weaknesses
- **AI renders could give adopters the wrong impression** if a dog looks better than it is; how close renders were to real dogs was never shown.
- **Small, early, self-reported results** from one test market, five weeks after launch.
- **One breed in phase one:** scaling to mixed breeds is harder than the film suggests.
- **Jury overlap** with a former Colenso partner on the Outdoor jury.

## Steal this
- **Give your ad's hero role to the cause.** If your ads always feature a person, pet, place or product user, cast the ones you exist to help.
- **Make the beneficiary specific and local:** a name, a distance, a link.
- **Make the media update itself** when the need is met.
- **Use technology to remove the barrier, not to show off:** here, a better photo.
- **Start with one narrow case** (one breed) and scale once it works.

## Brainstorm prompts
- Who or what is the "hero" in your client's ads, and could it be a real beneficiary?
- What's the unglamorous barrier (photos, forms, distance) that stops people acting on the cause?
- How could the media change in real time when the need is met?
- What share of your client's existing media could carry purpose without losing the sales message?

## Related
- Similar mechanic: Asset Donation · System Redesign · Live Context
- Pattern across cases:
  - **Ad space given to others, personalised by AI:** [Shah Rukh Khan-My-Ad](https://the-work-works.vercel.app/cases/2021-cadbury-shah-rukh-khan-my-ad.html) (local shops in a celebrity ad).
  - **Brand media given to a cause:** [Reverse Media Schedules](https://the-work-works.vercel.app/cases/2026-sea-cleaners-reverse-media-schedules.html), [Newspapers Inside the Newspaper](https://the-work-works.vercel.app/cases/2022-annahar-newspapers-inside-the-newspaper.html).
  - **Same brand, same purpose:** [Pedigree Caramelo](https://the-work-works.vercel.app/cases/2025-pedigree-caramelo.html) (Titanium 2025).
  - **AI and representation:** [Real Beauty Redefined for the AI Era](https://the-work-works.vercel.app/cases/2024-dove-real-beauty-ai-era.html) (the opposite stance: no AI bodies).
  - **Same Outdoor jury, other GP:** [Find Your Summer](https://the-work-works.vercel.app/cases/2024-magnum-find-your-summer.html).
- Precedents: Colenso/Pedigree "Doggelganger" (face-matching to shelter dogs); Pedigree Adoption Drive; the Child Replacement Programme.

## Tags
`problem/sameness`, `problem/invisible`, `mechanic/asset-donation`, `mechanic/data-driven`, `mechanic/system-redesign`, `mechanic/live-context`, `objective/systemic-change`, `objective/behavior-change`, `objective/sales`, `channel/dooh`, `channel/ooh`, `channel/digital-experience`, `craft/ai-generated`, `craft/3d`, `craft/creative-technology`, `tone/wholesome`, `topic/ai`, `industry/fmcg`, `audience/general`, `region/apac`, `budget/mid`, `award/grand-prix`

_Analyst confidence: medium. Draft analysis; results are labelled claimed or verified._
