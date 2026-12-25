# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-12-09 | Name = **JMA, Joyful Martial Arts**; never "JLM"; his name only in the memorial line | Paul renamed it three times in one day; a friend warned that a name built on a victim's name needs the family's consent |
| 2026-12-09 | Open source (CC BY-SA 4.0), "freedom first", not "a free martial art" | Freedom is the point; price is not |
| 2026-12-09 | Theme song = Hymn of Joy; recorded in 13 styles by song-of-songs, melody measured ≥ 80% per beat | A demo people hear beats a paragraph |
| 2026-12-10 | 中文 name **歡樂武道** (was 喜乐武术, then 快乐武学 in a WeChat group) | Same 欢乐 as 《欢乐颂》; 武学 (the study) over 武术 (the technique), since JMA trains what comes before the punch |
| 2026-12-10 | **This repo is the only source of truth**; agentic-portfolio keeps a read-only mirror | One recipe book, many kitchens. Deviation from REPO_PLAYBOOK: the truth is `data/jma.json` (JSON, not YAML) because the website already reads it and Node has no YAML parser built in |
| 2026-12-17 | **JMA101 explanations are cards, not one voice-over**: one time window per drill (what · why · how, en + 中文), short voice notes pinned to each card; built with ContentFactory `explain` (cf PR #27) | A 100-min voice-over is a second clock that drifts and can't be translated; Mayer 2023: words during the move (d = 1.31), spoken beats text on fast movement (d = 1.00) |
| 2026-12-17 | **Paid grades sell attention, never access**: every lesson stays free (CC BY-SA); grades pay for feedback on your own video, cohorts, 1:1 and workshops ([docs/JMA101.md](JMA101.md)) | Keeps "freedom first"; feedback on one's own video is what martial-arts members pay for; YouTube forbids in-person 1:1 as a membership perk |
| 2026-12-25 | **WeChat path B**: a personal 订阅号 with a family member in mainland China as 管理员 (Paul has a PRC ID but no +86 phone or real-name-verified WeChat, both required), Paul runs it; not the US-entity 服务号 (A) and not 视频号 only (C) | Free and live in 1–3 days, no LLC certificate or US$99 per-attempt verification. Cost: no API publishing (unverified accounts lost it in July 2025), so posts are pasted in the backend from `social/` output; A stays the upgrade path once JMA has an entity and traffic |
