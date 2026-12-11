# The Work Works: brainstorm with 499 Cannes Lions campaigns

**A Claude skill that thinks like a creative director who has studied 441 Cannes Grands Prix.** Paste a brief and get ideas grounded in what has actually won. Ask "has this been done?" before you pitch. Find the winner from another category that already solved your problem.

https://github.com/user-attachments/assets/eb8c94d0-38d3-4083-ab3e-f088757cffb3

499 Cannes Lions campaigns from 1999 to 2026 (497 Lion winners, 441 of them Grand Prix winners, counting the Grand Prix for Good and the Titanium Grand Prix), each taken apart the same way:

| | |
|---|---|
| **In seven words** | the idea, said simply |
| **Category tension** | what the category gets wrong or leaves unsaid |
| **Human truth** | the insight about people it is built on |
| **Move** | what the brand actually did |
| **Twist** | the unexpected turn that made it work |
| **Formula** | the brand-free pattern you can reuse |
| **Reuse when / avoid when** | where the pattern fits, and where it fails |

Plus 114 named **mechanics**, the reusable patterns behind the work (Built Proof, Asset Donation, Hijack, Turn Their Tool…), and 26 **problem types** that briefs start from (invisible, distrust, sameness, low budget…), each linked to the winners that solved them.

Browse the whole library, with films and images, at **[the-work-works.vercel.app](https://the-work-works.vercel.app)**.

## What you can ask

> Here's our brief: a regional bank wants under-30s to trust it with their first savings account. Give me three ideas.

> Has this been done? A beer brand turns its bottle caps into tokens fans can use to vote on the next limited flavour.

> Show me winners that made a boring category interesting.

> We're a mobile network outspent by a giant. What did brands in other categories do with the same problem?

![Demo: the skill flags an idea that already won, finds a fresh one, then turns a brief into a shortlist](assets/demo.gif)

> Jury-check this idea before Monday's pitch: …

For a brief, the skill finds the closest winners and the cross-category analogies, drafts twice as many ideas as it shows, cuts anything too close to a past winner, and writes up the survivors like winning case studies, with targets, never invented results.

## Install

**Claude Code** (as a plugin):

```
/plugin marketplace add yenfu-rustychen/the-work-works-skill
/plugin install the-work-works@the-work-works
```

**Claude.ai and the Claude desktop app:** download `the-work-works.zip` from the [latest release](https://github.com/yenfu-rustychen/the-work-works-skill/releases/latest), then go to Settings → Capabilities → Skills and upload it. Code execution must be on.

**Manually:** copy `skills/the-work-works` into `~/.claude/skills/` (or your project's `.claude/skills/`).

No API keys, no installs: the search script uses only the Python 3 standard library, and every case is plain markdown you can read yourself.

## Live connector (on request)

There is also a live connector that plugs the whole library into Claude through **Settings → Connectors → Add custom connector**. It is always up to date with new cases, and it can show the work's key frames alongside the analysis. Access is by request: [message me on LinkedIn](https://www.linkedin.com/in/yenfu-rustychen/).

## What's inside

```
skills/the-work-works/
├── SKILL.md                 how Claude uses the library
├── scripts/library.py       brief pack, originality check, search, analogies
├── data/library.json        the library, for the script
└── references/
    ├── method.md            brief → ideas, step by step; jury check; precedent board
    ├── mechanics.md         114 mechanics with their best examples
    ├── problems.md          26 problem types with the winners that solved them
    └── cases/               one card per case, plus INDEX.md
```

You can use the search without Claude:

```
python3 skills/the-work-works/scripts/library.py check "a bank that pays you to cancel your subscriptions"
```

## How the library was made, and how far to trust it

- **Awards** were checked against the festival's own archived winners lists where they survive. Where no list survives (none before 2004, and gaps in several categories up to 2007), each card says which trade press or agency source reports the Lion.
- **Results** are split on every card into **claimed** (by the brand or agency, usually from the case film) and **verified** (independent: filings, regulators, journalism). The gap is often large, and the cards say so.
- **Juries and controversies** are noted neutrally where sources report them: jurors from the winning agency's network, case-film claims later questioned, work that was pulled or criticised.
- **It is analysis, not the official record.** This is independent research, not affiliated with or endorsed by Cannes Lions, LIONS, or any brand or agency named. The campaigns, films and images belong to their owners; this repository holds only written analysis and links to the work.

Found an error? [Open an issue](https://github.com/yenfu-rustychen/the-work-works-skill/issues) with a source, and it will be fixed.

## License

The written analysis is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): use it, share it and adapt it for non-commercial purposes with credit. The search script is MIT-licensed. See [LICENSE.md](LICENSE.md).
