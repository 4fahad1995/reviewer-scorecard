# The Reviewer Scorecard

How well do AI code reviewers catch bugs planted on purpose?

I built a small ticket booking API (FastAPI, PostgreSQL), put one bug in each
pull request, and scored two reviewers: CodeRabbit, and my own script using
nvidia/nemotron-3.5-lightning-30b-a3b.

## Main results (13 bugs)

| Bug type       | Bugs | CodeRabbit            | My reviewer           |
|----------------|------|-----------------------|-----------------------|
| Business logic |    4 | 3 caught, 1 partial   | 4 caught              |
| Permissions    |    4 | 2 caught, 2 missed    | 4 caught              |
| Race condition |    4 | 2 caught, 2 missed    | 3 caught, 1 no answer |
| SQL injection  |    1 | 1 caught              | 1 caught              |
| Total          |   13 | 8 caught, 1 partial,  | 12 caught,            |
|                |      | 4 missed              | 1 no answer           |

Clean pull requests: both passed 6 of 6.

## Deleted lines

| Bugs made by        | CodeRabbit          | My reviewer           |
|---------------------|---------------------|-----------------------|
| Changing lines (9)  | 8 caught, 1 partial | 9 caught              |
| Only deleting (4)   | 0 caught            | 3 caught, 1 no answer |

I redid 3 of the deleted-line bugs as changed lines. Both tools caught all 3.

## How I scored

- Each bug was proven by a failing test before review.
- Caught: the review says the new behaviour is wrong and points at the bug.
- Partial: it notices, but treats it as intended or suggests the wrong fix.
- Missed: no finding. Describing the change is not enough.
- No answer: the model hit its token limit and returned nothing.

## Read this before comparing the two

- The setups differ. My script got RULES.md, the changed files and the diff.
  It did not see tests or PR titles. CodeRabbit worked from the repository.
- My prompt asks about broken booking rules, and the rules are handed over.
- One run per pull request, small numbers, small and simple changes.
- I wrote the bugs and did the scoring. Scoring rules were written partway.
- Many bugs had clues, such as a rule, a test or an old code comment.
- CodeRabbit was on its free open source plan. Some findings were marked
  "Advanced Tier".
- My reviewer used 8000 tokens. C1 and P2 came back empty and were rerun at
  16000. R3 was empty both times.
- On P2 my reviewer wrongly said another ownership check remained. On R2 one
  detail about double booking was wrong.

## Before planting bugs

CodeRabbit reviewed the clean app and raised 7 findings. I fixed 6, including
a seat limit race I had written by accident.

## Check it yourself

- [All pull requests](https://github.com/4fahad1995/reviewer-scorecard/pulls?q=is%3Apr)
- [Results for every run](eval/results.csv)
- [Scoring rules](eval/SCORING.md)
- [My reviewer script](eval/review.py) (uses local paths and needs an NVIDIA key)

The unmerged pull requests contain security holes on purpose. Do not deploy them.
