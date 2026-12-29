# AGENTS.md — JMA

**Rule 1: `data/jma.json` is JMA's only source of truth.** Every other copy (agentic-portfolio `content/jma/jma.json`)
is a read-only mirror made by `node scripts/sync-jma.mjs` in that repo. Change JMA here first, then sync.

| Path | What |
|---|---|
| `data/jma.json` | Everything JMA says. Every visible string is `{en, zh}`; English is the truth, 中文 a Beijing-style retelling. Shape documented in agentic-portfolio AGENTS.md (the JMA row). |
| `data/join.json` · `.github/ISSUE_TEMPLATE/host-jma.yml` | The join hub at the top of futuremake.io/jma (mirrored by agentic-portfolio `scripts/sync-jma.mjs`, gated there by `scripts/test-jma-join.mjs`): live channels with an https url, open seats with NONE (never a placeholder), the hello line, share text, host steps, poster code, the 30-day metric. A seat turns live only when a real group exists: add its url here by PR. The issue form is how a stranger raises a hand to host. |
| `brand/` · `scripts/make_brand.py` | The logo (`jma01-logo.png`, the one master) and every outlet's file made from it: transparent logo, round-safe avatars (800/512/192/180/32), banners at each outlet's published size and safe area. Re-run `uv run --with pillow python scripts/make_brand.py` after changing the master. `brand/README.md` says which file goes where and which outlet carries it yet. |
| `docs/CONSTITUTION.pdf` · `scripts/make_constitution_pdf.py` | The Articles as a PDF for the WeChat group (中文 first, then English). Regenerate after any change to `docs/CONSTITUTION.md`, then copy it to agentic-portfolio `public/jma/jma-constitution.pdf` (the China-reachable link). |
| `social/intro.md` | Paul's intro for every outlet, verbatim (中文 first, then English). The README carries it between `intro:start`/`intro:end` markers; `make check` fails on drift. Change the file, then copy the block into the README. An outlet too small for both languages takes one whole language, never a rewrite. |
| `docs/YOUTUBE.md` · `data/youtube/` | The YouTube channel: the spec (cut, words, metadata, gates, OEC) and one metadata file per video (`<slug>.json`, ContentFactory `youtube` format, file paths `~/Movies/JMA-youtube/…`) plus `ledger.json` (url, id, visibility); unedited originals in `data/youtube/raw/` (`raw: true`, PRIVATE, channel `UCqLFG0-ujOD4Fp0nZe2Tz2A` JMA Raw 原片, own `ledger.json`). Check with `node engine/cli.mjs youtube check --meta …` in ContentFactory, upload with `youtube upload --channel UCrHlwlFtMfzZ2nJqEFJN--A --ledger data/youtube/ledger.json` through the signed-in debug Chrome (port 9222). Footage never enters git. |
| `data/references.json` | Related repos/pages → README `## References` (generated; `make refs`). |
| `scripts/check.mjs` | The gate (`make check`): bilingual, name rules, memorial rule, 3×3 moves, CC BY-SA, milestone order, 988; `--selftest`; `--write`. |
| `GOAL.md` · `docs/DECISIONS.md` · `docs/STATUS.md` | The 10X contract, the decision log, and where to resume. |
| `docs/GROUP.md` | The WeChat group strategy: cases and root causes, the first audience (parents of kids 6–14 via churches and Chinese schools), channels with platform rules, the 30-day targets and the kill line. |
| `docs/JMA101.md` | The first filmed session: three levels, two audiences, cards built with ContentFactory `explain`, paid grades (attention, never access). Footage stays out of git. Status board: `data/jma.json` → `jma101` (states `shipped · draft · next · yours`, gated by `make check`). |
| `docs/SMART.md` | The goals as numbers that can fail, the champion rubric and the ecosystem leverage table. |
| `docs/VIDEO_MVPHO.md` · `scripts/mvpho_cut.py` | The MVPHO video plan (evidence per letter incl. V = stacked velocities, 6 episodes, safety red lines) and the review-cut builder (`python3 -I scripts/mvpho_cut.py en` or `zh`; segments are data at the top; reads `~/Movies/JMA-2026-12-16-movement-mv/shorts/src/`, writes `mvpho/`). Footage stays out of git. |
| `social/` (posts/<id>/post.json · ledger.json · policy.json) | One post → every outlet via ContentFactory `syndicate` (skill `/syndicate`). Never publish, or record `published`, without `syndicate approve --by Paul`. |
| `docs/CHAMPIONS.md` | The offer to champions. Keep stage labels honest; no affiliation claims; no named targets here. |
| `docs/SEVEN_DAYS.md` | The SBRO week: daily clip list, the number per day, the day-7 film. Each night: measure, cut, add to `social/`. |
| `docs/CONSTITUTION.md` · `docs/CONSTITUTION_RESEARCH.md` | The Articles of JMA (v0 DRAFT, not ratified; ≤1,000 words, en + 中文): six ends, Article I safety (strengthen-only), listed powers, founder power ends 2027-07-26, change by 2/3 after 7 days, 10 families ratify. The research file says why each line exists (US method, institutions that lasted, California law ⚖️). Never name an app, place or person in the Articles. |
| `docs/PLAYBOOK.md` (§7 page flow: one-page click-through; §6 invitations: jma-join, business channel first) | How a JMA piece gets made: read before the next article, video or invitation. |

Hard rules:
- Name: JMA = Joyful Martial Arts = 歡樂武道; song 《欢乐颂》. Never JLM, 喜乐武术, 快乐武术, 快乐武学, "a free martial art".
- Jacky Jiecai Liang (梁杰财) is named only in `memorial`, never in title/name/plain, and nothing is sold in his name.
- Milestones change in two places together: here (`milestones`) and AIW (github.com/wjlgatech/AIW) `data/weeks.yml` `tracks:` (with its zh twin).
- No private data: no names of private people, no family contact details, no session recordings without consent.
- Branch → PR; never push to main. Doc-sync: a feature change ships with CHANGELOG + README + this file.
