# The method

How to turn a brief into ideas a Cannes jury would respect, using the library as evidence. The other modes follow: originality check, analogies, precedent board and jury check.

## Answer a brief

Run `python3 scripts/library.py brief "<the full brief, plus any context>"` first. It returns the problem type, the closest winners, winners from other industries that solved the same problem, and mechanics worth trying.

The pack matches words, so treat it as a first pass, not the answer. Before writing:
- Decide the brief's real problem type yourself (see `references/problems.md`) and run `search --tag problem/<type>` for it, plus one or two `search` runs in your own words for the core problem (e.g. "challenger outspent by giants", "everyone thinks the products are the same").
- If the other-industry winners in the pack are weak, run `analogies` with the problem described in plain words.
- Open the useful cases with `case <id> --short`. Read a full card only for the one or two you build on most.

Write in plain, confident creative language. Never mention the script, tags, ids or this method. Link every case you mention to its page.

**Two depths.** Use the standard process below by default: it should take about a dozen script calls. Add the steps marked **Full** only when the person asks for a pitch, a jury check, "go deep" or "pressure-test these", or when the brief is clearly high-stakes.

1. **The brief in one line**, then the real problem behind it, the category tension, and 2 human truths worth building on. Find truths in the gap between what people say and what they do, in the habit or ritual around the product, and in the thing the category is too polite to admit. A truth should make the audience think "that's me", not "that's a nice sentiment".
2. **Draft** about twice as many ideas as you will show, using **three methods from three different families** in `references/ideation-methods.md` (e.g. "Give something a second job", "Move it into another category", "Build the proof"). Translate at least one "other industries" winner to this brand: keep the human truth, change the object, channel or format. A neighbouring category (a bank for an insurer) doesn't count as another industry. **Full:** also run `whitespace` with the brief and try at least one of its less crowded mechanics.
3. **Jury pass, before showing anything.** Judge every draft like a tough Cannes juror, against the closest winners:
   - Can it be said in one line?
   - Is it genuinely surprising?
   - Is the insight true?
   - Can the product really do it, and would it create proof, not just claims?
   - What is the main risk?

   Run `check` on all drafts at once (`check "<idea 1>" "<idea 2>" …`). Drop or rework any that come back VERY CLOSE. Then do the structural check `check` can't: for every idea translated from a case, put your formula next to that case's formula. If yours is the same formula with new nouns, it is VERY CLOSE whatever the score; change the human truth, the object or the twist. Run `pressure` once with the main mechanic of every survivor (`pressure "<mechanic 1>" "<mechanic 2>" …`).

   Then **score** the survivors with `references/scoring.md` (seven criteria in whole points, with originality capped by `check` and `pressure`). An idea at 3.5–3.9 gets one refine pass on its weakest criterion (**Full:** up to two). Cut what stays under 3.5. If fewer ideas survive than the person asked for, show the ones that do and say so plainly; don't pad the list with weak ideas.
4. **Shortlist:** a quick table of the surviving ideas: name · one line · score out of 5 and verdict · weakest criterion · nearest winner.
5. **Idea pages.** Show 3 ideas, or the number the person asked for. Write each one like a winning case, as if it had already been made, but with targets, never invented results. Use the closest winners as the model. Keep each section to 2–4 tight lines, specific to this brand.

   **By default use the short page:** title and subtitle, the fact line, the Idea DNA table (in seven words, category tension, human truth, move, twist, formula), then **Snapshot**, **The idea**, **Execution**, **Proof and measures**, **Why it could win**, **Risks** and **Built on**.

   **Use the full page** when the person asks for depth ("write it up properly", "full case", one idea rather than several):
   - **Title** and a one-line subtitle
   - **Idea DNA:** in seven words · category tension · human truth · move · twist · conversion · formula · reuse when · avoid when
   - **Snapshot:** the whole idea in one paragraph
   - **The first thing people see:** the key visual or film moment, in words
   - **Context:** the brand, the market and the cultural moment
   - **Business problem:** what it solves, for whom
   - **Insight:** the truth it is built on, and the evidence for it
   - **The idea:** what happens, step by step
   - **Mechanic:** the pattern(s) it uses, named from the library where they fit, one line each
   - **Execution:** channels, phases and timing; what gets made
   - **Craft:** what has to be done brilliantly (writing, design, film, tech, casting)
   - **Proof and measures:** the proof it would create and how to measure it, labelled as targets
   - **Why it could win:** the jury argument and the Lions it fits
   - **Risks:** how it could fail or backfire, and how to reduce that
   - **Steal this:** the transferable principle
   - **Push it further:** 2 questions
   - **Built on:** the past winners it learns from (linked) and what is new

   **Layout, the same for every idea:** the title as a heading, the subtitle in italics, then one fact line: "Brand · Audience · Lions it fits · Jury verdict". The Idea DNA as a two-column table. Then each section as a bold label with short sentences or 2–4 bullets. No commentary between sections, no repeated caveats, no emojis. A horizontal rule between ideas.
6. **My pick:** the strongest idea, and what to make or test first. Run the **pre-mortem** on it with `references/premortem.md`: the 2–3 most likely ways it fails, each with how to prevent it. **Full:** run `risks` first for how the closest real winners went wrong.
7. **Inspiration board:** 4–6 linked winners, one line each on why it matters to this brief. When you cite a result, say whether it was claimed or verified.

End by offering next steps in plain words, e.g. "Want me to push one of these further, check another idea, or turn this into a pitch board?"

## Has it been done?

1. Run `check` with the idea. Open the cards of the 1–2 closest cases and compare the idea, the mechanic and the twist properly.
2. Compare formulas, not just words: `check` can miss an idea that repeats a winner's move in new words. Then give a one-line verdict: very close, related or no close match, naming the case(s). "No close match" is not a quality verdict.
   If you know a famous precedent outside Cannes Lions (another award show, or work that never entered), name it too and say it comes from general knowledge, not the library.
3. A short table: what the idea shares with the closest case, and what is genuinely different.
4. Three ways to push it away from the precedent. Change the truth, the object, the channel or the twist, not just the execution. Rate each push.
5. The "watch out for" notes of the mechanics it uses.

The library holds Cannes Lions winners only; say so if the idea might exist elsewhere.

## Steal from other categories

1. Run `analogies` with the brief, adding `--category` if the brief's industry isn't obvious.
2. For each analogy: one line on the shared problem, then translate the move into one idea for this brief (same human truth, new object, channel or format). Give each a name and seven words.
3. Run `check` on the 3 best translations. Rework any that end up VERY CLOSE to a case.
4. Pick the strongest 2 and say why the analogy makes them better than an in-category idea.

## Precedent board

For a pitch deck: a set of relevant winners, each teaching something different.

1. Run `brief`, plus `analogies` for 1–2 out-of-category picks.
2. Choose cases that each teach something different; avoid three cases with the same mechanic.
3. For each: title, brand, agency, year, top Lion, the idea in seven words, why it matters to this brief in one line, and its results labelled claimed or verified. Link the case page so the team can watch the film.
4. End with the 2–3 patterns the board shows, as provocations for the team.

## Jury check

Pressure-test an idea the way a Cannes jury and a sceptical client would.

1. Run `check` with the idea.
2. Run `pressure` on its main mechanic.
3. Score it with `references/scoring.md`: each of the seven criteria 1–5 with one line of reasoning, the weighted total and the verdict. Apply the originality cap.
4. The pre-mortem: `risks`, then the 2–3 failure modes from `references/premortem.md` that apply, each with how to prevent it. (`risks` matches words; ignore cases it returns that don't resemble the idea.)
5. The Lions it could realistically enter, and which close winners those juries rewarded.
6. The 3 questions a sceptical client or jury president would ask, with the best answer to each.
7. What would raise the weakest score: one refine pass, using a method from `references/ideation-methods.md`.

## What the library has learned about winning work

Patterns that recur across the winners. Use them as questions, not rules.

- **Start from a tension and a truth, then pick a mechanic.** Ideas that start from an execution or a technology rarely survive the jury pass.
- **Proof beats claims.** The strongest cases built something real (a product, a service, a data set, a law changed) rather than a film about good intentions.
- **The product is the hero or the means.** Juries reward work where the brand's own product, asset or behaviour is what makes the idea possible.
- **Simple enough to repeat.** Many Grand Prix ideas can be retold in one sentence by someone who only heard about them.
- **Case films overstate.** Results in case films are often the agency's own numbers, with short measurement windows. The cards separate claimed from verified; the gap is often large.
- **Purpose needs follow-through.** Purpose work that wins and then quietly stops attracts criticism later. Ask what happens after the award.
