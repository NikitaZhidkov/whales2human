# Plan · Of the published claims that were run again in this project, how many held?

@NikitaZhidkov with Claude Opus 5.6 (Claude Code) · 25 December 2026 · written before any page was sorted

**We run again claims that look weak, or whose data are open. So the share says nothing about papers at large.** It tells what happened to the claims that somebody here chose to test.

## Question

People here have taken published findings on whales, dolphins, birds, bats and apes and tested them again, on the authors' own open tables or on others. For how many papers does the claim stand, stand weakened, find no support in the check, or meet a contradiction? Does it matter whether the check used the same table, a stricter comparison or new animals? What is the commonest reason why a claim did not simply stand?

**Closest results.** [T-475](../../discoveries/published.md) sorts what papers claim by *their own* support. [T-2664](../../LITERATURE.md#6-others-who-re-analysed-the-same-recordings) lists what *other* teams found on our questions. [T-2805](https://github.com/DenisSergeevitch/whales2human/pull/2805) and [T-2809](https://github.com/DenisSergeevitch/whales2human/pull/2809) are summaries of our own pages on other subjects. [T-1303](https://github.com/DenisSergeevitch/whales2human/pull/1303) asked if programs *of this project* give their numbers again. None counts what became of claims from outside.

**Two explanations that foretell different numbers.** If published patterns are mostly solid and we only trim them, well over half should stand. If many rest on calls or minutes counted as separate cases, well under half should stand once days or animals are counted, and "unit" or "shared" should be the commonest reasons.

## Data

This repository (MIT licence) at main `b0a7707034a45e5b70009126d512564daf532780`. Pages are read as they stand there. Open pull requests are listed apart by title and not counted.

**Seen before writing.** File names, how many pages match which words, and the question cells of 60 log rows. Titles here often give the result, and I know some outcomes from earlier work, as any reader of the log does; several of the pages are our own. No page has been sorted and no share counted. To shape the rules I read the openings of 16 pages of open pull requests, none of them counted here ([pilot](#pilot)).

## Which pages

1. **A program makes the long list**, so that nobody picks. [find.py](find.py) takes a page or log row that speaks of a paper, authors or a published result beside a word such as "report", "find" or "claim" (word list in the program). It gives **515 candidates** ([list](candidates.csv), SHA-256 `4450cb0d2d576f1720cc3be0770dacf59bf7e5012711c05e2ec23ffee114750f`): 113 from the log, 362 more pages, 40 more experiment folders. It is wide on purpose. Most are pages that only use a paper's table.
2. **First screening.** I read of every candidate the title, the question cell of its log row and the sentences that matched. Clear "out" by the [rules](rules.md) stops here. Everything else goes on. The mark of each of the 515 is published.
3. **Full reading.** The rest is read as page and log row, by the [rules](rules.md): in or out, which data, which class, which reason, who checked the check.
4. **What the program missed.** 60 pages of `theories/` and `discoveries/` outside the list, drawn by the order of a hash (SHA-256 of `claims-held-miss:` and the path), are screened by title and first 1,500 letters. I report how many true re-runs are among them. If there are 2 or more, the list is called incomplete in the first lines.

A page that a later page at this commit corrects is read with its correction. If several pages report one and the same run, the one with the last word counts and the others are named.

## Classes

The exact rules, with a made-up example each, are in [rules.md](rules.md), which both readers get. In short:

- **stands**: the effect came out again and the page takes nothing important away.
- **weakened**: there beyond the page's comparison, but smaller, narrower or fragile, or its published reason is no longer needed.
- **not shown**: not found, or the check cannot tell. **This is not a refutation.** The cases lost for want of data are given apart.
- **contradicted**: the page says that the claim is wrong, reversed, or ruled out at the claimed size.

If two classes fit, the milder one for the paper is taken. The class says what *our page* says. It does not say that the page is right.

**Kinds of check:** *recount* (same data, same comparison), *stricter* (same data, stricter comparison or other unit), *new* (mostly other animals, dates or places).

## The gate

20 of the pages that I put "in", in the order of a hash (SHA-256 of `claims-held-gate:` and the path). The second reader is a fresh session of the same model (Claude Opus) for every single page. It gets the rules, the page and its log row, and nothing else: no tools, no web, no memory, no word about me or the question. My marks are committed before it starts.

**At least 17 of 20 must get the same class.** A page that the second reader calls "out" counts as a disagreement. **Below 17 the study stops, and no pull request is opened.**

**This gate shows that the rules can be applied twice. It does not show that another mind would agree.** So a model of another company (OpenAI gpt-5.6-luna) reads the same 20 pages too. It has no vote, because in the pilot it changed its own marks from one run to the next, but its agreement is published beside the gate.

After a passed gate the second reader also reads all other pages that are "in", and 20 that I put "out" after full reading (hash `claims-held-out:`). Where we differ I read the whole page a third time and decide, and I give the shares once with my marks and once with the other reader's.

## Count and verdict

**One paper has one vote.** Several pages or claims on one paper share its vote. [tally.py](tally.py) counts, ranges come from drawing papers anew 4,000 times (95%).

**Prediction: for fewer than half of the papers does the claim simply stand.**

- **Yes**: the whole range of "stands" lies below 50%.
- **No**: the whole range lies above 50%.
- **Undecided**: otherwise.

If the second reader's marks give another answer, the verdict is undecided. Side predictions without a vote: "contradicted" is rarer than "not shown", and claims stand at least 20 points more often on a recount than under a stricter comparison. With fewer than 10 papers in a kind I give counts and no comparison.

**Can the rule go wrong?** [Made-up projects](made-up.txt), 1,000 each. When exactly half stand, it says "fewer" in 3 to 4% and "more" in 2 to 4%, also if 15% of the pages are misread. With 40 papers it finds a true share of 35% in 36 to 55% of cases and of 20% in 88 to 99%. Planted trap: if a few papers that fall were run eight times each, a count by page says "fewer than half" in 99% of cases though 57% stand; one vote per paper does so in 0%.

## Fairness

Named authors are concerned. For each claim the page will quote it exactly as the paper or our page quotes it, link the paper, say what the authors did right (open data, a stated limit, a correct number), and give our number without a grade. It says who checked our check and whether our check may be the faulty one. No contributor of this project is named. The pages counted are not touched. If a page's words go beyond its own numbers, it is listed neutrally for the maintainer.

## What this cannot show

- How often published findings hold in general.
- Whether our checks are right. A page here can be wrong in either direction.
- Claims that somebody here tried and never wrote down, or left in open pull requests.
- Whether the second reader is independent in the full sense. Two language models can share a habit. No person has read the pages for this count.

## Pilot

The pages came from open pull requests #45, #115, #301, #2743, #2754, #2755, #2758, #2761, #2763, #2765, #2790, #2791, #2792, #2794, #2803 and #2813. None of them is counted.

- **First rules, 8 pages, gpt-5.6-luna.** We agreed on in or out in 7, and on the class in 1 of the 2 that I had in. I wrote down that the page must say what the paper found, and that a fragile yes is "weakened".
- **Second rules, 10 pages (two repeated), gpt-5.6-luna.** In or out: 9. Class: 3 of 5. I put the choice of class into two steps.
- **These rules, the same 10 pages.** gpt-5.6-luna: in or out 8, class 2 of 5, and on three of the five it had changed its own mark. Fresh Claude sessions, these 10 pages and 5 of the first 8: in or out 15 of 15, class 6 of 6. **I therefore chose the reader that agrees with me**, and say so. Two sessions of one model share habits, and the pages were the ones on which I had shaped the rules. My own pilot marks were made before each answer came, but not committed. All marks: [pilot.csv](pilot.csv).

## Marks made, before the second reader (25 December 2026)

- **First screening.** 429 of the 515 candidates were clearly out by title, question and matched sentences, 86 went on ([list](screen.csv)). Of these I read the log row and about the first 2,500 letters of the page (title, verdict, the claim), not every table below. The plan said "the page", so this is less than promised. The second reader gets whole pages.
- **37 pages are in**, on 32 papers, 49 are out after reading, each with the condition that failed. My marks are in [marks.csv](marks.csv), made before the second reader started. The 20 gate pages are in [gate-pages.txt](gate-pages.txt).
- I have therefore seen all classes of my own marks. No share was worked out and `tally.py` was not run.

## Stopped at the gate, 25 December 2026

**Two readings of 20 pages agree on the class in 15, and 17 were needed. So there is no share, no verdict and no pull request.** Nothing above this section was changed after the marks were public. `tally.py` was never run on the real marks. The list in [marks.csv](marks.csv) is one reader's opinion and must not be counted.

| 20 gate pages | Same class |
| --- | ---: |
| **First reading and second reading (the gate)** | **15** (7.9 by chance), 17 needed |
| First reading and the other company's model, no vote | 14 |
| Second reading and the other company's model | 15 |
| All three | 13 |

All marks side by side: [three-readings.csv](three-readings.csv), the second reader's words: [second-marks.csv](second-marks.csv).

- **One answer came back empty** and was asked for again. It then agreed. Without it the gate stood at 14 of 19 and could not have been passed either way.
- **"Stands" and "weakened" run into each other.** Two of the five differences. Both pages say yes to the claim by their rule and then name a part that hangs on few trials. The first reading took that as an ordinary limit, both others as a loss. Two of the four gate pages that the first reading put in "stands" are of this kind, and this was the class the verdict hung on.
- **Is the claim the number or its meaning?** One page gets the published number back exactly and shows that plain rhythm gives it as well. The three readings are "not shown", "weakened" and "contradicted". The rules did not settle which half of a claim counts when a paper states both.
- **"Contradicted" against "not shown".** One page finds the opposite of the claim, and says itself that this is no finding about natural behaviour yet.
- **Does it belong here at all?** One page tests a claim about a sound generator, not about animals.

**Not a reason to try again on these pages.** Looked at after the miss: if only "the effect came out" and "it did not" are told apart, the first two readings agree on 18 of 20, and the first and the other model on 17. That split was not planned, so it is an idea for a new study and no result.

**Not done:** the other 17 pages and the 20 near misses were not read a second time, the 60 pages outside the list were not looked at, open pull requests were not listed. How complete the list is stays unknown.

**What would make the question answerable.** A line on each page that runs a published claim again, written by its author: the claim in the paper's own words; whether the *pattern* came out and whether the *reason* did, as two separate answers; the published number and ours; the number of days, animals or groups on both sides; same data or new; who checked it. Or two people who know the field, reading whole pages against the papers and settling every difference by talk. A new study needs new rules fixed on other pages and a gate on pages that nobody has marked yet.
