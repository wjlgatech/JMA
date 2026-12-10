# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

- References: AIW now points at github.com/wjlgatech/AIW (renamed from all-in-worldmodel, 2026-12-10).

- Repo born (2026-12-10): `data/jma.json` moved here from agentic-portfolio `content/jma/jma.json` as JMA's only source of
  truth; `scripts/check.mjs` gate (bilingual pairs, the name 欢乐武学 / Joyful Martial Arts, retired wording, memorial
  rule, 3×3 moves, licence, milestone order, 988; selftest 8/8); `data/references.json` → generated README table
  (anyagent, AIW, rsi-os, allin-anything playbooks, song-of-songs, the website).

### Investigated / Rejected
- Keeping JMA inside agentic-portfolio: one truth, but not forkable by coaches without forking a personal website.
- YAML for the data: the website already reads JSON, and a YAML parser would be the gate's first dependency.
