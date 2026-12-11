# GOAL — JMA (Joyful Martial Arts · 歡樂武道)

## Verbatim intent
Paul, 2026-12-10: "move the context to an independent repo & project folder github.com/wjlgatech/JMA (as only source of
Ground Truth, open source) and Projects/JMA. Reference github.com/wjlgatech/<anyagent|AIW|rsi> and the corresponding
super-repo playbooks."

## Eval of the request
- **Strong:** JMA was a section inside a personal website. One open repo makes it forkable (CC BY-SA), reviewable by
  coaches, and impossible to fork into two truths.
- **Weak:** a repo is not a result. The 12X is measured in people taught, not in files.
- **Risk:** the memorial line names a real person whose family has not been asked (see README · Honest edges).

## The 10X, defined so it can fail
**12 people taught all nine moves by 2027-03-09** (the `twelve` block in `data/jma.json`). Interim, on AIW's clock:
M1 by 2026-12-28 = 2 coaches have checked the matrix + 6 drill videos exist; M2 by 2027-02-01 = 30 consented sessions.

## Milestones
| # | By | Done when (runnable) |
|---|---|---|
| R0 | 2026-12-10 | repo public, `make check` green in CI, agentic-portfolio mirrors `data/jma.json` (`sync-jma.mjs --check` exit 0) |
| M1 | 2026-12-28 | `milestones.list[0]` evidence filled: 2 coach reviews + 6 videos linked |
| M2 | 2027-02-01 | 30 consented sessions recorded (AIW track) |
| M3 | 2027-02-22 | swimming held out: −15% error after 5 sessions |
