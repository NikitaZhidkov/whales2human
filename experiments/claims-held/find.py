"""List every page or log row that may have run a published claim again. It says nothing about what a page found.

python3 -I experiments/claims-held/find.py ROOT > experiments/claims-held/candidates.csv      (ROOT: a checkout of main at the commit in plan.md)

Net 1, the log: a dated row of LOG.md whose title or question cell matches SAYS or names an author with a year. Every page of theories/ or
        discoveries/ linked in the title cell, else the first README of experiments/ linked there or in the question,
        becomes a candidate. A row that links neither stays as the row itself.
Net 2, the pages: a page of theories/ or discoveries/ (no README) whose first 2,500 letters, link targets cut away,
        match SAYS, and which links a paper outside this repository anywhere, or names a year behind an author there.
Net 3, the experiments: the same for a README.md in a folder of experiments/ that no candidate of nets 1 and 2 links.
"""
import csv, re, sys
from pathlib import Path

WHO = r"(?:et al\.?|\band others\b|\bauthors?\b|\bpapers?\b|\bpreprint\b|\bstud(?:y|ies)\b|\bthesis\b|\b[A-Z][\w'’-]+,? \(?(?:19|20)\d\d\)?)"
VERB = (r"\b(?:report(?:s|ed)?|f(?:ind|inds|ound)|claim(?:s|ed)?|describe[sd]?|sa(?:y|ys|id)|show(?:s|ed|n)?|conclude[sd]?|wrote|writes"
        r"|suggest(?:s|ed)?|argue[sd]?|state[sd]?|propose[sd]?|observed?|saw|see|noted?|measured?|estimate[sd]?|separate[sd]?|predict(?:s|ed)?)\b")
SAYS = re.compile(
    rf"{WHO}[^.\n|]{{0,160}}{VERB}|{VERB}[^.\n|]{{0,80}}{WHO}"
    r"|\bas (?:published|reported|described)\b|\breported (?:by|in|that)\b"
    r"|\bthe (?:reported|published) (?:[\w'“\"-]+ ){0,3}(?:finding|result|claim|effect|link|pattern|rule|law|accent|forecast|difference|decline|rise|fall|rate|share|preference|response|answer|increase|decrease|order|trend|change|size|number|numbers|accuracy|separation|match)\b"
    r"|\bpublished (?:finding|result|claim|effect|link|pattern|rule|law|forecast|difference|study|test|analysis|report)s?\b"
    r"|\b(?:replicat|reproduc|re-?analy|re-?test)\w*", re.I)
PAPER = re.compile(r"https?://[^)\s]*(?:doi\.org/|nature\.com/articles|royalsocietypublishing|biorxiv|ncbi\.nlm|pmc\.|plos|elifesciences|frontiersin"
                   r"|sciencedirect|wiley|academic\.oup|science\.org|pnas\.org|springer|arxiv|cell\.com|peerj|mdpi|jstor|tandfonline|aip\.org|int-res|osf\.io)", re.I)
YEAR = re.compile(r"\b[A-Z][\w'’-]+(?: et al\.?| and [A-Z][\w'’-]+| and others)?,? \(?(?:19|20)\d\d\b")
LINK = re.compile(r"\]\(([^)]*)\)")


def plain(text):
    return LINK.sub("]", text)


def target(link, base, root):
    link = link.split("#")[0].split("?")[0]
    link = re.sub(r"^https://github\.com/DenisSergeevitch/whales2human/(?:blob|tree)/[^/]+/", "/", link)
    if "://" in link or not link:
        return None
    p = (root / link.lstrip("/")) if link.startswith("/") else (base / link)
    try:
        return p.resolve().relative_to(root).as_posix() if p.exists() else None
    except ValueError:
        return None


def candidates(root):
    root = Path(root).resolve()
    found, linked = {}, set()

    def add(key, net):
        found.setdefault(key, set()).add(net)

    for n, line in enumerate((root / "LOG.md").read_text(encoding="utf-8").splitlines(), 1):
        if not re.match(r"\| *20\d\d-", line):
            continue
        cell = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cell) < 5:
            continue
        asked = plain(cell[1] + " | " + cell[4])
        if not (SAYS.search(asked) or YEAR.search(asked)):
            continue
        t = [target(x, root, root) for x in LINK.findall(cell[1])]
        pages = [x for x in t if x and re.match(r"(theories|discoveries)/.*\.md$", x) and not x.endswith("README.md")]
        if not pages:
            t += [target(x, root, root) for x in LINK.findall(cell[4])]
            t = [x + "/README.md" if x and (root / x).is_dir() else x for x in t]
            pages = [x for x in t if x and re.match(r"experiments/.*README\.md$", x) and x != "experiments/README.md"][:1]
        for x in pages or [f"LOG.md row of {plain(cell[1])[:60].replace(',', ' ')}"]:
            add(x, "log")
    for folder in ("theories/current", "theories/failed", "discoveries"):
        for p in sorted((root / folder).glob("*.md")):
            text = p.read_text(encoding="utf-8", errors="ignore")
            head = plain(text[:4000])[:2500]
            if p.name != "README.md" and SAYS.search(head) and (PAPER.search(text) or YEAR.search(head)):
                add(p.relative_to(root).as_posix(), "page")
    for key in found:
        if (root / key).is_file():
            base = (root / key).parent
            linked |= {target(x, base, root) for x in LINK.findall((root / key).read_text(encoding="utf-8", errors="ignore"))}
    for p in sorted((root / "experiments").glob("*/README.md")):
        key = p.relative_to(root).as_posix()
        text = p.read_text(encoding="utf-8", errors="ignore")
        head = plain(text[:4000])[:2500]
        if key not in linked and SAYS.search(head) and (PAPER.search(text) or YEAR.search(head)):
            add(key, "experiment")
    return found


if __name__ == "__main__":
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["page", "nets"])
    for key, nets in sorted(candidates(sys.argv[1]).items()):
        out.writerow([key, " ".join(sorted(nets))])
