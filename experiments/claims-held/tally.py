"""Shares of published claims by what became of them. One paper has one vote.

python3 -I tally.py rows.csv          the count: rows.csv holds paper,data,class,reason,checked for each page and claim
python3 -I tally.py --agree a.csv b.csv   the gate: two readings of the same pages (page,class)
python3 -I tally.py --made-up         how often the rule is wrong, on made-up projects only
"""
import csv, random, sys
from collections import Counter, defaultdict

CLASSES = ("stands", "weakened", "not shown", "contradicted")
DRAWS = 4000


def share(rows, wanted, votes):
    """votes: list of papers (with repeats when redrawn). Each paper gives the share of its rows in the class."""
    return sum(rows[p].count(wanted) / len(rows[p]) for p in votes) / len(votes)


def interval(rows, wanted, rng, draws=DRAWS):
    papers = sorted(rows)
    got = sorted(share(rows, wanted, rng.choices(papers, k=len(papers))) for _ in range(draws))
    return got[int(.025 * draws)], got[int(.975 * draws) - 1]


def verdict(low, high):
    return "yes, fewer than half stand" if high < .5 else "no, more than half stand" if low > .5 else "undecided"


def by_paper(table, keep=lambda r: True):
    rows = defaultdict(list)
    for r in table:
        if keep(r):
            rows[r["paper"]].append(r["class"])
    return rows


def show(name, rows, rng):
    if not rows:
        return print(f"{name}: none")
    print(f"{name}: {len(rows)} papers, {sum(map(len, rows.values()))} claims run")
    for c in CLASSES:
        low, high = interval(rows, c, rng)
        n = sum(v.count(c) for v in rows.values())
        print(f"   {c:<13}{100*share(rows, c, sorted(rows)):5.0f}%  ({100*low:.0f} to {100*high:.0f})   {n} rows")


def count(path):
    table = list(csv.DictReader(open(path, encoding="utf-8")))
    bad = [r for r in table if r["class"] not in CLASSES]
    if bad:
        sys.exit(f"unknown class: {bad[:3]}")
    rng = random.Random(20261225)
    rows = by_paper(table)
    show("All", rows, rng)
    print("Planned verdict:", verdict(*interval(rows, "stands", rng)))
    for kind in ("recount", "stricter", "new"):
        show(f"Data: {kind}", by_paper(table, lambda r: r["data"] == kind), rng)
    print("Main reason, rows that do not simply stand:", Counter(r["reason"] for r in table if r["class"] != "stands").most_common())
    papers = defaultdict(set)
    for r in table:
        if r["class"] != "stands":
            papers[r["reason"]].add(r["paper"])
    print("... papers:", {k: len(v) for k, v in sorted(papers.items(), key=lambda x: -len(x[1]))})
    print("Checked by somebody else, by class:", {c: dict(Counter(r["checked"] for r in table if r["class"] == c)) for c in CLASSES})


def agree(a, b):
    a, b = ({r["page"]: r["class"] for r in csv.DictReader(open(x, encoding="utf-8"))} for x in (a, b))
    if set(a) != set(b):
        sys.exit("the two readings do not hold the same pages")
    same = sum(a[p] == b[p] for p in a)
    expected = sum(Counter(a.values())[c] * Counter(b.values())[c] for c in set(a.values())) / len(a)
    print(f"{same} of {len(a)} pages in the same class, {expected:.1f} by chance")
    for p in sorted(a):
        if a[p] != b[p]:
            print("  differs:", p, "|", a[p], "|", b[p])


def made_up():
    rng = random.Random(7)
    print("papers  true share  misread   says yes  says no  undecided   (1,000 made-up projects each)")
    for n in (25, 40, 60):
        for true in (.2, .35, .5, .65, .8):
            for wrong in (0, .15):
                got = Counter()
                for _ in range(1000):
                    rows = {}
                    for i in range(n):
                        size = rng.choice((1, 1, 1, 1, 2, 2, 3, 5))
                        base = rng.random() < true                       # pages on one paper mostly agree
                        real = ["stands" if (base if rng.random() < .8 else rng.random() < true) else "not shown" for _ in range(size)]
                        rows[i] = [("not shown" if c == "stands" else "stands") if rng.random() < wrong else c for c in real]
                    got[verdict(*interval(rows, "stands", rng, 200)).split(",")[0]] += 1
                print(f"{n:5} {100*true:9.0f}% {100*wrong:8.0f}% {got['yes']/10:9.1f}% {got['no']/10:7.1f}% {got['undecided']/10:8.1f}%")
    print("\nPlanted trap: 40 papers, 65% stand, but five papers that do not stand were run eight times each.")
    page = paper = 0
    for _ in range(1000):
        rows = {i: ["stands" if rng.random() < .65 else "not shown"] for i in range(35)}
        rows.update({100 + i: ["not shown"] * 8 for i in range(5)})
        flat = {(i, j): [c] for i, v in rows.items() for j, c in enumerate(v)}
        page += verdict(*interval(flat, "stands", rng, 200)).startswith("yes")
        paper += verdict(*interval(rows, "stands", rng, 200)).startswith("yes")
    print(f"'fewer than half' is said in {page/10:.1f}% with one vote per page, in {paper/10:.1f}% with one vote per paper")


if __name__ == "__main__":
    if sys.argv[1] == "--made-up":
        made_up()
    elif sys.argv[1] == "--agree":
        agree(*sys.argv[2:4])
    else:
        count(sys.argv[1])
