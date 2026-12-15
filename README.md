<p align="center">
  <img src="assets/banner-readme.614d1da2.png" alt="The Work Works: your CD’s CD (the creative director’s creative director), a Claude skill for brainstorming advertising ideas with Cannes Lions winners taken apart into tension, human truth, move, twist and formula" width="100%">
</p>
<p align="center"><sub>Independent analysis. Not affiliated with, sponsored or endorsed by Cannes Lions, LIONS or Informa. The Cannes Lions name and logo are trademarks of their owner and are used only to identify the festival whose winners are analysed.</sub></p>

<h1 align="center">The Work Works: your CD’s CD</h1>

<p align="center">
  <b>The creative director’s creative director. Brainstorm, check and score advertising ideas against 499 Cannes Lions campaigns, 441 of them Grand Prix winners.</b><br>
  Paste a brief and get ideas grounded in what has actually won. Ask "has this been done?" before you pitch.
</p>

<p align="center">
  <img alt="campaigns: 499" src="https://img.shields.io/badge/campaigns-499-16181D">
  <img alt="Grands Prix: 441" src="https://img.shields.io/badge/Grands_Prix-441-F2E15C">
  <img alt="mechanics: 114" src="https://img.shields.io/badge/mechanics-114-2944C8">
  <img alt="years: 1999–2026" src="https://img.shields.io/badge/years-1999%E2%80%932026-5A5F67">
  <img alt="Claude: skill + plugin" src="https://img.shields.io/badge/Claude-skill_%2B_plugin-D97757">
  <img alt="license: CC BY-NC 4.0" src="https://img.shields.io/badge/license-CC_BY--NC_4.0-lightgrey">
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-you-can-ask">What you can ask</a> ·
  <a href="#featured-winners">Featured winners</a> ·
  <a href="#the-mechanics">Mechanics</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="https://the-work-works.vercel.app">Browse the library</a>
</p>

> **AI on its own gives you the average of every ad it has read about. This gives it the record of what actually won, and asks it to check every idea against that record before you see it.**

<p align="center">
  <a href="https://github.com/user-attachments/assets/eb8c94d0-38d3-4083-ab3e-f088757cffb3"><img src="assets/poster.0e08552d.png" alt="Play the 1-minute tour of The Work Works: from a brief to ideas checked against Cannes Lions winners" width="100%"></a>
</p>

## What is The Work Works?

**The Work Works is a library of 499 Cannes Lions campaigns from 1999 to 2026, each taken apart into the same parts, packaged as a skill for Claude.** It helps creatives, strategists and marketers brainstorm advertising ideas, check whether an idea has already won, and learn the patterns behind award-winning work. 497 of the campaigns won a Lion and 441 won a Grand Prix, counting the Grand Prix for Good and the Titanium Grand Prix.

Every campaign gets the same breakdown, its **Idea DNA**:

| Part | What it captures |
|---|---|
| **In seven words** | the idea, said simply |
| **Category tension** | what the category gets wrong or leaves unsaid |
| **Human truth** | the insight about people it is built on |
| **Move** | what the brand actually did |
| **Twist** | the unexpected turn that made it work |
| **Formula** | the brand-free pattern you can reuse |
| **Reuse when / avoid when** | where the pattern fits, and where it fails |

On top of that: 114 named **mechanics** (the reusable patterns behind the work) and 26 **problem types** (how briefs actually start: invisible, distrust, sameness, low budget…), each linked to the winners that solved them. Every result is labelled **claimed** (by the brand or agency) or **verified** (by an independent source).

## Why this exists

Ask any AI for campaign ideas and you get confident, familiar answers: often a famous winner with the nouns changed, and nobody in the room notices until the jury does. Creative teams have the opposite problem: the record of what won, why it won and what happened next is scattered across case films that often overstate their own results.

The Work Works puts that record inside Claude, checked and taken apart the same way for every campaign, and makes it part of the process: ideas come from methods with winning precedent, are checked against the library, scored against real anchors, and the pick is stress-tested against real failures.

## How it works

<p align="center">
  <img src="assets/pipeline.6bf13f41.png" alt="How the skill answers a brief: brief, ideas, check, pressure, score, pre-mortem, pages. Ideas are checked against the Cannes Lions record and the pick gets a pre-mortem" width="100%">
</p>

1. **Brief:** the real problem behind the brief, the category tension and two human truths worth building on.
2. **Ideas:** drafted with three of twelve ideation methods from different families (take something away, give something a second job, move it into another category, build the proof…), each shown working in Grand Prix winners. For pitches it also suggests "whitespace": mechanics that have solved this kind of problem but are not crowded.
3. **Check:** each idea is compared with all 499 campaigns, by words and then by formula, and the skill is told to rework anything too close to a past winner.
4. **Pressure:** how crowded is the idea's pattern among winners, and is it rising or fading? A crowded pattern caps the originality score unless the twist is structurally new.
5. **Score:** seven weighted criteria (human truth, originality, proof, clarity, brand role, craft, reach), each anchored to a real winner, with rules against inflated scores and a refine loop for ideas that are close.
6. **Pre-mortem:** ten ways winning work has gone wrong (overclaimed results, purpose that lapsed, partners who objected, consent, scams, culture borrowed without standing), with the real cases, run on the pick.
7. **Pages:** the best ideas written up like winning case studies, with targets, never invented results.

## What the data says

<p align="center">
  <img src="assets/trend.012f5a38.png" alt="Dumbbell chart: share of Cannes Lions winners using each mechanic, before 2012 vs 2020 on. Rising: News Timing 5% to 27%, Borrowed Authority 2% to 19%, Built Proof 0% to 8%, System Redesign 0% to 8%. Fading: Participation 38% to 11%, Literalize 25% to 10%, Everyday Surreal 12% to 1%, Ad as Franchise 7% to 0%" width="90%">
</p>

Because every campaign is tagged with the same mechanics, the library can measure how winning work has changed. Among the campaigns in this curated library, ideas that ask the audience to take part, or that turn a metaphor into an object, were the most common before 2012; since 2020 the winners increasingly ride the news, borrow an authority's weight, or build something real that proves the point. Part of the shift reflects the festival itself, which added Lions after 2012 (Creative Data, Glass, SDGs and others) that reward this kind of work. The skill uses these trends when it judges your ideas. Every mechanic's count and trend: [references/saturation.md](skills/the-work-works/references/saturation.md).

## What you can ask

| Ask | What you get |
|---|---|
| *"Here's our brief: a regional bank wants under-30s to trust it with their first savings account. Give me three ideas."* | The closest winners and winners from other industries, a shortlist after a jury-style pass, and the best ideas written up like winning case studies (with targets, never invented results) |
| *"Has this been done? A beer brand turns its bottle caps into tokens fans use to vote on the next flavour."* | An originality check against every campaign in the library, the closest winners, and ways to push the idea away from them |
| *"Show me winners that made a boring category interesting."* | Linked examples, each with its idea in seven words and its results labelled claimed or verified |
| *"We're a mobile network outspent by a giant. What did brands in other categories do?"* | Winners from other industries that solved the same problem, translated into moves for your brand |
| *"Jury-check this idea before Monday's pitch."* | Scores for clarity, truth, originality, proof and risk, and the questions a jury president would ask |

<p align="center">
  <img src="assets/demo.gif" alt="Demo: the skill flags an idea that already won a Cannes Grand Prix, finds a fresh one, then turns a brief into a shortlist" width="90%">
</p>

## Install

**Claude Code** (as a plugin):

```
/plugin marketplace add yenfu-rustychen/the-work-works-skill
/plugin install the-work-works@the-work-works
```

**Claude.ai and the Claude desktop app:** download `the-work-works.zip` from the [latest release](https://github.com/yenfu-rustychen/the-work-works-skill/releases/latest), then go to **Settings → Capabilities → Skills** and upload it. Code execution must be on.

**Manually:** copy `skills/the-work-works` into `~/.claude/skills/` (or your project's `.claude/skills/`).

**Other AI agents** (it is a standard agent skill, so it should also work in Cursor, Codex, Gemini CLI and others), with the [skills](https://skills.sh) installer:

```
npx skills add yenfu-rustychen/the-work-works-skill
```

No API keys and nothing else to install: the search script uses only the Python 3 standard library, and every case is plain markdown you can read yourself.

### Live connector (on request)

A live connector plugs the whole library into Claude through **Settings → Connectors → Add custom connector**. It is always up to date with new cases, and it can show the work's key frames alongside the analysis. Access is by request: [message me on LinkedIn](https://www.linkedin.com/in/yenfu-rustychen/).

## Featured winners

A few of the 499 campaigns, each with its idea in seven words. Every link opens the full case: the film, the Idea DNA, the results and the risks.

| Campaign | Brand | Launched | Top Lion | The idea in seven words |
|---|---|---|---|---|
| [Whassup?](https://the-work-works.vercel.app/cases/1999-budweiser-wassup.html) | Budweiser | 1999 | Film Grand Prix, 2000 | Friends on the phone yell one word. |
| [The Hire (BMW Films)](https://the-work-works.vercel.app/cases/2001-bmw-the-hire.html) | BMW | 2001 | Cyber Grand Prix, 2002 | Make films people choose; the car stars. |
| [Evolution](https://the-work-works.vercel.app/cases/2006-dove-evolution.html) | Dove | 2006 | Cyber Grand Prix, 2007 | Watch an ordinary face become a billboard. |
| [Gorilla](https://the-work-works.vercel.app/cases/2007-cadbury-gorilla.html) | Cadbury | 2007 | Film Grand Prix, 2008 | Make an ad that feels like chocolate. |
| [The Man Your Man Could Smell Like](https://the-work-works.vercel.app/cases/2010-old-spice-the-man-your-man-could-smell-like.html) | Old Spice | 2010 | Film Grand Prix, 2010 | Talk to the woman who buys it. |
| [Dumb Ways to Die](https://the-work-works.vercel.app/cases/2012-metro-trains-dumb-ways-to-die.html) | Metro Trains Melbourne | 2012 | Integrated Grand Prix, 2013 | A catchy song about dying stupidly. |
| [Fearless Girl](https://the-work-works.vercel.app/cases/2017-state-street-global-advisors-fearless-girl.html) | State Street Global Advisors | 2017 | Titanium Grand Prix, 2017 | A bronze girl stares down Wall Street's bull. |
| [The Whopper Detour](https://the-work-works.vercel.app/cases/2018-burger-king-the-whopper-detour.html) | Burger King | 2018 | Titanium Grand Prix, 2019 | The rival's restaurant becomes your coupon. |
| [Three Words (Trois mots)](https://the-work-works.vercel.app/cases/2025-axa-three-words.html) | AXA | 2025 | Titanium Grand Prix, 2025 | Domestic violence covered like a fire. |

[Browse all 499 campaigns →](https://the-work-works.vercel.app)

## The mechanics

The patterns that come up most often across the winners. The skill names them when it explains why an idea works.

| Mechanic | What it is | Winners |
|---|---|---|
| **Participation** | The audience completes the idea: they play, hunt, submit, vote, create or show up, and their actions are the campaign. | 107 |
| **Utility** | The idea is a useful service, tool or programme people actually use, not a message about one. | 104 |
| **Literalize** | Make something abstract (a soundtrack, a feeling, a benefit, a metaphor) physically present on screen or in the world. | 84 |
| **News Timing** | The reveal is timed to a moment when the world's attention is already on the subject, often as a single exclusive. | 83 |
| **Cultural Reference** | Invoke a shared cultural icon (a fairytale, a film, an artwork) and give it a twist. | 75 |
| **Borrowed Format** | Repurpose a familiar, trusted information format (a periodic table, a nutrition label, a map, a receipt, a legal document) to carry the message. | 68 |
| **Reframe** | Rename or reclassify something (cows as 'workers', a product as a 'citizen') so an existing, widely accepted framework (labour law, rights, insurance) suddenly applies. | 62 |
| **Borrowed Authority** | An endorsement, permission or blessing from a figure with far more moral or cultural weight than the brand carries the idea. | 61 |

All 114, with when to use each and what to watch out for: [references/mechanics.md](skills/the-work-works/references/mechanics.md).

## What's inside

```
skills/the-work-works/
├── SKILL.md                 how Claude uses the library
├── scripts/library.py       brief pack, originality check, pattern pressure, whitespace, risks, search
├── data/library.json        the library, for the script
└── references/
    ├── method.md            brief → ideas, step by step; jury check; precedent board
    ├── methods.md           12 ideation methods in 4 families, each with winners
    ├── scoring.md           the jury scorecard: 7 weighted criteria anchored to winners
    ├── premortem.md         10 ways winning ideas went wrong, with the cases
    ├── saturation.md        every mechanic's count and trend across three eras
    ├── mechanics.md         114 mechanics with their best examples
    ├── problems.md          26 problem types with the winners that solved them
    └── cases/               one card per campaign, plus INDEX.md
```

The search also works without Claude:

```
python3 skills/the-work-works/scripts/library.py check "a bank that pays you to cancel your subscriptions"
```

## How the library was made, and how far to trust it

- **Awards** were checked against the festival's own archived winners lists where they survive. Where no list survives (none before 2004, and gaps in several categories up to 2007), each card says which trade press or agency source reports the Lion.
- **Results** are split on every card into **claimed** (by the brand or agency, usually from the case film) and **verified** (independent: filings, regulators, journalism). The gap is often large, and the cards say so.
- **Juries and controversies** are noted neutrally where sources report them: jurors from the winning agency's network, case-film claims later questioned, work that was pulled or criticised.
- **It is analysis, not the official record.** This is independent research, not affiliated with or endorsed by Cannes Lions, LIONS, Informa, or any brand or agency named. The Cannes Lions name and logo are their owner's trademarks. The campaigns, films and images belong to their owners; this repository holds only written analysis and links to the work.

## What it's not for

- **Not the official record.** It's independent analysis of Cannes Lions winners, not a replacement for the festival's archive or the work itself.
- **Not media planning, budgeting or production.** It helps with the idea and the argument for it.
- **Not a copy machine.** Cases are evidence of what worked; the skill is told to rework anything too close to a past winner, not to reproduce it.
- **Not finished copy or design.** It writes ideas up like case studies; the craft is still yours.

## Limitations

- **Cannes Lions only, and curated.** The 499 campaigns are mostly Grand Prix winners, not every Lion, so trends are strong signals rather than a census. Work that won elsewhere, or never entered, isn't in the library; the skill is told to name famous outside precedents from general knowledge.
- **The search matches words, not meaning.** An idea that copies a winner's structure in new words can slip past the first check, which is why the skill also compares formulas itself.
- **Older years have thinner records.** No official winners lists survive before 2004, so those Lions rest on labelled trade-press sources.
- **It is a snapshot.** The library grows in batches; the live connector is always the newest version.

Found an error? [Open an issue](https://github.com/yenfu-rustychen/the-work-works-skill/issues) with a source, and it will be fixed.

## FAQ

**What is a Claude skill?**
A folder of instructions and reference files that Claude loads when a task needs it. Once installed, you don't call it by name: ask for campaign ideas or paste a brief, and Claude uses the library.

**Is it free?**
Yes. The skill, the search script and the website are free. The written analysis is licensed CC BY-NC 4.0 (free for non-commercial use with credit) and the script is MIT.

**Does it include the ads themselves?**
No. The repository holds written analysis only. Each case links to its page on [the-work-works.vercel.app](https://the-work-works.vercel.app), where you can watch the film and see the work.

**Which years and awards does it cover?**
Campaigns from 1999 to 2026 that won (or, in 2 cases, were shortlisted) at the Cannes Lions International Festival of Creativity: Grands Prix, Titanium, Gold, Silver and Bronze Lions across Film, Outdoor, Cyber, Media, Direct, PR, Creative Effectiveness and other categories.

**How does "has this been done?" work?**
It compares your idea with the core idea, move, twist and formula of every campaign in the library and rates the overlap: very close, related or no close match. It matches words, not meaning, so Claude also compares the idea's structure with the closest winners itself, and names famous precedents outside Cannes it knows of.

**Can it make up results?**
The skill is told never to: new ideas get targets, not invented numbers, and every result quoted from a past campaign is labelled claimed or verified.

**How is originality scored?**
In two ways. First, the idea is compared with every campaign in the library (very close, related or no close match). Second, the idea's main pattern is checked for saturation: if many winners already use it, originality is capped unless the twist is structurally new. Both rules are in [references/scoring.md](skills/the-work-works/references/scoring.md).

**Does it work with other AI assistants?**
It is written as a standard agent skill, so the `npx skills` installer should add it to Cursor, Codex, Gemini CLI and other agents (only Claude is tested). The case cards and guides are plain markdown, and the search script runs anywhere with Python 3.

## Cite

If you use The Work Works in research, writing or teaching, please cite it (GitHub's **Cite this repository** button gives APA and BibTeX):

> The Work Works: Cannes Lions campaigns taken apart (2026). https://github.com/yenfu-rustychen/the-work-works-skill

## License

The written analysis is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): use it, share it and adapt it for non-commercial purposes with credit. The search script is MIT-licensed. See [LICENSE.md](LICENSE.md).
