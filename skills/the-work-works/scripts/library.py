#!/usr/bin/env python3
"""Search The Work Works library of Cannes Lions winners from the command line.

Standard library only. Run it from anywhere:

  python3 scripts/library.py brief "<the brief, pasted in full>"
  python3 scripts/library.py check "<an idea, in one or two sentences>"
  python3 scripts/library.py check "<idea 1>" "<idea 2>" "<idea 3>"   (compact, several at once)
  python3 scripts/library.py search "<words>" [--tag problem/distrust] [--limit 8]
  python3 scripts/library.py analogies "<the problem>" [--category beer]
  python3 scripts/library.py case <case-id> [--short]   (--short: Idea DNA, snapshot, results, risks only)
  python3 scripts/library.py mechanic "<mechanic name>"

Matching is word-based, not semantic: describe briefs and ideas in plain,
concrete words (brand, category, audience, problem, what happens).
"""

import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "library.json").read_text(encoding="utf-8"))
CASES = DATA["cases"]
MECHANICS = DATA["mechanics"]          # tag -> {name, what, when, watch}
PROBLEMS = DATA["problems"]            # tag -> definition
INDUSTRY_WORDS = DATA["industry_words"]

NOTE = ("Draft analysis: results are labelled claimed (by the brand or agency) or verified "
        "(independent). Say which when you repeat one, and respect any sensitivity note.")

STOP = set("""a an the and or of to in on for with without by at from as is are was were be been it its this that
these those your our their my we you they he she i not no but if so than then into over under about
brand brands campaign campaigns idea ideas make makes made want need help client clients how what who which
when where why can could would should will do does did get got more most very just also like""".split())

IDEA_FIELDS = ("in_seven_words", "move", "twist", "formula", "conversion")


def tokens(text):
    return [w for w in re.findall(r"[^\W_][\w\-']+", str(text).lower()) if w not in STOP and len(w) > 2]


def score(q, fields):
    s = 0.0
    for text, w in fields:
        toks = Counter(tokens(text))
        for t in q:
            if t in toks:
                s += w * (1 + min(toks[t], 3) * 0.2)
            elif len(t) > 4 and any(x.startswith(t[:5]) for x in toks):
                s += w * 0.4
    return s


def sec(c, name):
    return c["sections"].get(name, "")


def case_fields(c):
    dna = c["idea_dna"]
    tags = " ".join(t.replace("/", " ").replace("-", " ") for t in c["tags"])
    return [
        (f"{c['title']} {c['brand']}", 3),
        (tags, 3),
        (" ".join(str(dna.get(k, "")) for k in ("category_tension", "human_truth", "formula"))
         + " " + " ".join(dna.get("reuse_when") or []), 2.5),
        (" ".join(str(v) for v in dna.values()), 1.5),
        (sec(c, "Snapshot") + " " + sec(c, "Insight") + " " + sec(c, "Brief / Business problem"), 1),
        (" ".join(c["sections"].values()), 0.15),
    ]


def industry(c):
    return [t for t in c["tags"] if t.startswith("industry/")]


def infer_industries(text, category=""):
    toks = set(tokens(text + " " + category))
    hits = []
    for ind, words in INDUSTRY_WORDS.items():
        w = set(words.split()) | set(ind.split("-"))
        n = len(toks & w)
        if category and (category.lower().strip() in (ind, ind.replace("-", " ")) or category.lower() in words):
            n += 5
        if n:
            hits.append((n, ind))
    hits.sort(reverse=True)
    return [f"industry/{i}" for _, i in hits[:2]]


def problem_matches(q):
    out = []
    for tag, d in PROBLEMS.items():
        s = score(q, [(tag.split("/", 1)[1].replace("-", " ") + " " + d, 1)])
        if s > 0:
            out.append((s, tag, d))
    return sorted(out, key=lambda x: -x[0])


def structure_fields(c):
    dna = c["idea_dna"]
    probs = " ".join(t.split("/", 1)[1].replace("-", " ") for t in c["tags"]
                     if t.split("/", 1)[0] in ("problem", "objective", "audience"))
    return [
        (probs, 3),
        (" ".join(str(dna.get(k, "")) for k in ("category_tension", "human_truth")), 2.5),
        (" ".join(dna.get("reuse_when") or []), 2),
        (sec(c, "Insight") + " " + sec(c, "Brief / Business problem"), 0.6),
    ]


def analogies(brief, category="", limit=6, exclude=()):
    q = tokens(brief)
    own = set(infer_industries(brief, category))
    near = sorted(((score(q, case_fields(c)), c) for c in CASES), key=lambda x: -x[0])[:8]
    weight = Counter()
    for s, c in near:
        if s > 0:
            for t in c["tags"]:
                if t.startswith(("problem/", "objective/")):
                    weight[t] += 1
    for _, tag, _ in problem_matches(q)[:4]:
        weight[tag] += 3
    scored = []
    for c in CASES:
        if c["id"] in exclude or (own and own & set(industry(c))):
            continue
        shared = [t for t in c["tags"] if t in weight]
        if not any(t.startswith("problem/") for t in shared):
            continue  # an analogy must share a real problem, not just a goal
        s = sum(weight[t] for t in shared) * 1.5 + score(q, structure_fields(c))
        if s > 0:
            scored.append((s, shared, c))
    scored.sort(key=lambda x: -x[0])
    picked, seen = [], set()
    for s, shared, c in scored:  # one case per industry, for range
        ind = tuple(industry(c)) or ("none",)
        if ind in seen:
            continue
        seen.add(ind)
        picked.append((shared, c))
        if len(picked) >= limit:
            break
    return own, picked


def head(c):
    return f"{c['title']} — {c['brand']}, {c['year']}"


def link(c):
    return f"page: {c['url']} | {c['top_award']} | card: references/cases/{c['id']}.md"


def dna_lines(c, keys):
    out = []
    if c.get("sensitivity"):
        out.append(f"- SENSITIVITY: {c['sensitivity']}")
    for k in keys:
        v = c["idea_dna"].get(k)
        if v:
            out.append(f"- {k.replace('_', ' ')}: " + ("; ".join(v) if isinstance(v, list) else str(v)))
    return out


def plain(tag):
    return tag.split("/", 1)[1].replace("-", " ")


# ---------- commands ----------

def cmd_brief(text, limit=5):
    q = tokens(text)
    if not q:
        return "Paste the brief (or its main paragraphs) in plain words."
    own_ind = set(infer_industries(text))

    def closeness(c):
        s = score(q, case_fields(c))
        return s + 8 if s and own_ind & set(industry(c)) else s

    top = [c for s, c in sorted(((closeness(c), c) for c in CASES), key=lambda x: -x[0]) if s > 0][:limit]
    own, picked = analogies(text, "", 4, exclude={c["id"] for c in top})
    out = ["# Brief pack", "", NOTE, "", "## What kind of problem this looks like"]
    out += [f"- {plain(t)}: {d}" for _, t, d in problem_matches(q)[:4]] or ["- (no clear match; judge from the brief)"]
    out += ["", "## Closest winners"]
    for c in top:
        out += [f"\n### {head(c)}", link(c)]
        out += dna_lines(c, ("in_seven_words", "category_tension", "human_truth", "move", "twist", "formula", "avoid_when"))
        if c["results_claimed"]:
            out.append("- results (claimed): " + " ".join(c["results_claimed"][:2])[:300])
    out += ["", "## From other industries (same problem, different category)",
            "Excluded category: " + (", ".join(plain(t) for t in sorted(own)) or "none detected")]
    for shared, c in picked:
        out += [f"\n### {head(c)} ({', '.join(plain(t) for t in industry(c)) or 'n/a'})", link(c)]
        if shared:
            out.append("- shared problem / goal: " + ", ".join(plain(t) for t in shared))
        out += dna_lines(c, ("in_seven_words", "human_truth", "move", "formula"))
    count = Counter(t for c in top + [c for _, c in picked] for t in c["tags"] if t in MECHANICS)
    out += ["", "## Mechanics worth trying"]
    for t, n in count.most_common(5):
        m = MECHANICS[t]
        out.append(f"- **{m['name']}** (used by {n} of these winners): {m['what']}")
        if m["watch"]:
            out.append(f"  - watch out: {m['watch']}")
    out += ["", "Next: follow references/method.md. Run `check` on every idea before showing it."]
    return "\n".join(out)


def rank_check(idea, limit=5):
    q = list(dict.fromkeys(tokens(idea)))
    if len(q) < 2:
        return q, []

    def tiers(c):
        core = set(tokens(" ".join([c["title"]] + [str(c["idea_dna"].get(k, "")) for k in IDEA_FIELDS])))
        mid = set(tokens(sec(c, "The idea") + " " + sec(c, "Mechanic") + " " + sec(c, "Snapshot"))) - core
        rest = set(tokens(" ".join(c["sections"].values()))) - core - mid
        return core, mid, rest

    T = {c["id"]: tiers(c) for c in CASES}
    n = len(CASES)
    idf = {t: math.log((n + 1) / (1 + sum(1 for a, b, _ in T.values() if t in a or t in b))) + 0.3 for t in q}
    total = sum(idf.values())
    res = []
    for c in CASES:
        a, b, r = T[c["id"]]
        core = [t for t in q if t in a]
        cov = (sum(idf[t] for t in core) + 0.5 * sum(idf[t] for t in q if t in b)
               + 0.15 * sum(idf[t] for t in q if t in r)) / total
        if cov > 0:
            res.append((cov, core + [t for t in q if t in b], c))
    res.sort(key=lambda x: -x[0])
    return q, res[: max(1, min(limit, 10))]


def level(cov, first=False):
    return "VERY CLOSE" if cov >= (0.38 if first else 0.5) else "RELATED" if cov >= 0.25 else "NO CLOSE MATCH"


WORD_NOTE = ("This check compares words, not structure: an idea that copies a winner's move in new words "
             "(another category, another object) can score low. Also compare the idea's formula with the closest "
             "cases' formulas yourself, and name any famous precedent outside Cannes Lions that you know of.")


def cmd_check_many(ideas):
    out = ["# Originality check (several ideas)", "", WORD_NOTE]
    for n, idea in enumerate(ideas, 1):
        q, top = rank_check(idea, 3)
        if len(q) < 2:
            out += ["", f"## {n}. {idea}", "- Too short: describe what happens, where, for whom."]
            continue
        out += ["", f"## {n}. {idea}", f"**{level(top[0][0], True) if top else 'NO CLOSE MATCH'}**"]
        for i, (cov, shared, c) in enumerate(top):
            out.append(f"- {level(cov, i == 0)} ({cov:.0%}): {head(c)} · {c['url']} · "
                       f"{c['idea_dna'].get('in_seven_words', '')} · formula: {c['idea_dna'].get('formula', '')[:220]}")
    return "\n".join(out)


def cmd_check(idea, limit=5):
    q, top = rank_check(idea, limit)
    if len(q) < 2:
        return "Describe the idea in at least one full sentence (what happens, where, for whom)."
    verdict = level(top[0][0], True) if top else "NO CLOSE MATCH"
    out = ["# Originality check", "", f"Idea: {idea}", "",
           f"**Overall: {verdict}**" + (f" (closest overlap {top[0][0]:.0%})" if top else ""),
           "Overlap is word-level similarity with each winner's core idea, weighted by how rare each word is. "
           "It says whether the idea repeats a past Cannes Lions winner, not whether it is good.", "", WORD_NOTE, "", "## Closest cases"]
    for i, (cov, shared, c) in enumerate(top):
        out += [f"\n### {level(cov, i == 0)} ({cov:.0%}) — {head(c)}", link(c)]
        if shared:
            out.append("- shared words: " + ", ".join(shared[:12]))
        out += dna_lines(c, ("in_seven_words", "move", "twist", "formula"))
    weight = Counter()
    for cov, _, c in top[:3]:
        for t in c["tags"]:
            if t in MECHANICS:
                weight[t] += cov
    for t, m in MECHANICS.items():
        s = score(q, [(m["name"] + " " + m["what"], 1)])
        if s:
            weight[t] += 0.05 * s
    out += ["", "## Mechanics the idea seems to use"]
    for t, _ in weight.most_common(3):
        m = MECHANICS[t]
        out.append(f"- **{m['name']}**: {m['what']}" + (f"\n  - watch out: {m['watch']}" if m["watch"] else ""))
    out += ["", "## What to do with this",
            "- VERY CLOSE: name the case it repeats and change the core (the human truth, the object or the twist), not just the execution.",
            "- RELATED: say what is genuinely new compared with the case, and make that the headline.",
            "- NO CLOSE MATCH: it doesn't repeat a past winner in this library. Still judge it on clarity, surprise, truth and proof."]
    return "\n".join(out)


def cmd_search(query, tag=None, limit=8):
    q = tokens(query)
    pool = [c for c in CASES if not tag or tag in c["tags"]]
    if q:
        ranked = [c for s, c in sorted(((score(q, case_fields(c)), c) for c in pool), key=lambda x: -x[0]) if s > 0]
    else:
        ranked = sorted(pool, key=lambda c: (-c["award_rank"], -int(c["year"] or 0)))
    out = [f"# Search: {query or ''}{' [' + tag + ']' if tag else ''} ({len(ranked)} matches)", "", NOTE]
    for c in ranked[:limit]:
        out += [f"\n### {head(c)}", link(c)] + dna_lines(c, ("in_seven_words", "formula"))
    return "\n".join(out)


def cmd_analogies(text, category="", limit=6):
    own, picked = analogies(text, category, limit)
    out = ["# Winners from other industries", "", NOTE, "",
           "Excluded (the brief's own category): " + (", ".join(plain(t) for t in sorted(own)) or "none detected; add --category")]
    for shared, c in picked:
        out += [f"\n### {head(c)} ({', '.join(plain(t) for t in industry(c)) or 'n/a'})", link(c)]
        if shared:
            out.append("- shared problem / goal: " + ", ".join(plain(t) for t in shared))
        out += dna_lines(c, ("in_seven_words", "category_tension", "human_truth", "move", "formula"))
    if not picked:
        out.append("- No structural match. Describe the problem itself, e.g. 'nobody trusts us', 'outspent by a giant'.")
    out += ["", "Translate each move into the brief's own world: keep the human truth, change the channel, object or format."]
    return "\n".join(out)


SHORT_SECTIONS = ("Idea DNA", "Snapshot", "Results", "Risks & weaknesses", "Steal this")


def cmd_case(case_id, short=False):
    ids = [c["id"] for c in CASES if case_id.lower() in c["id"].lower()]
    if not ids:
        return f"No case matches '{case_id}'. Use search."
    if len(ids) > 1 and case_id not in ids:
        return "Several cases match: " + ", ".join(ids)
    cid = case_id if case_id in ids else ids[0]
    text = (ROOT / "references" / "cases" / f"{cid}.md").read_text(encoding="utf-8")
    if not short:
        return text
    parts = text.split("\n## ")
    keep = [parts[0]] + [p for p in parts[1:] if p.split("\n", 1)[0].strip() in SHORT_SECTIONS]
    return "\n## ".join(keep)


def cmd_mechanic(name):
    q = name.lower().strip()
    for t, m in MECHANICS.items():
        if q in (m["name"].lower(), t, t.split("/", 1)[1]):
            cases = [c for c in CASES if t in c["tags"]]
            cases.sort(key=lambda c: (-c["award_rank"], -int(c["year"] or 0)))
            out = [f"# {m['name']}", "", f"**What it is:** {m['what']}", f"**When to use it:** {m['when']}",
                   f"**Watch out for:** {m['watch']}", "", f"## Winners that use it ({len(cases)})"]
            out += [f"- [{head(c)}]({c['url']}): {c['idea_dna'].get('in_seven_words', '')}" for c in cases]
            return "\n".join(out)
    import difflib
    names = {m["name"].lower(): m["name"] for m in MECHANICS.values()}
    near = [names[n] for n in difflib.get_close_matches(q, names, n=3, cutoff=0.6)]
    near += [m["name"] for m in MECHANICS.values() if q[:5] in m["name"].lower() and m["name"] not in near]
    qt = tokens(name)
    by_def = sorted(((score(qt, [(m["name"] + " " + m["what"] + " " + m["when"], 1)]), m["name"]) for m in MECHANICS.values()),
                    reverse=True)
    near += [n for s, n in by_def[:4] if s > 0 and n not in near]
    return f"No mechanic called '{name}'." + (" Did you mean: " + ", ".join(near) if near else " See references/mechanics.md.")


def main(argv):
    if len(argv) < 2 or argv[0] not in ("brief", "check", "search", "analogies", "case", "mechanic"):
        if argv[:1] == ["search"]:
            argv.append("")
        else:
            print(__doc__)
            return 1
    cmd, args = argv[0], argv[1:]
    opts, rest, i = {}, [], 0
    while i < len(args):
        if args[i] == "--short":
            opts["short"] = True
            i += 1
        elif args[i].startswith("--") and i + 1 < len(args):
            opts[args[i][2:]] = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    text = " ".join(rest)
    limit = int(opts.get("limit", 0)) or None
    if cmd == "brief":
        print(cmd_brief(text, limit or 5))
    elif cmd == "check":
        print(cmd_check_many(rest) if len(rest) > 1 else cmd_check(text, limit or 5))
    elif cmd == "search":
        print(cmd_search(text, opts.get("tag"), limit or 8))
    elif cmd == "analogies":
        print(cmd_analogies(text, opts.get("category", ""), limit or 6))
    elif cmd == "case":
        print(cmd_case(text, bool(opts.get("short"))))
    elif cmd == "mechanic":
        print(cmd_mechanic(text))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
