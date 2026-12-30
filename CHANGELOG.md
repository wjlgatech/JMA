# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## 2026-12-11
- Chinese name is now **歡樂武道**, always in Traditional characters (Paul: it sounds like 欢乐舞蹈, a joyful dance); was 欢乐武学. Song stays 《欢乐颂》.

## [Unreleased]

### Changed (2026-12-29)
- JMA × AIW section title → "JMA x AIW: When Martial Arts meets AI World Models" (中文「JMA x AIW：当武术遇上 AI 世界模型」). **Why:** Paul's wording; the subject first, not the woodblock metaphor.

### Added (2026-12-29, JMA × AIW)
- `milestones.intro{what, why, how, more}`: the JMA × AIW section opens with AIW's own what · why · how (≤ 25 words each, 中文 twin) and one link to futuremake.io/aiw, where AIW's levels 2 and 3 live. Gated in `scripts/check.mjs` (planted defect: a missing why). **Why:** Paul: the section lacked AIW basic context; a Level-1 intro is enough here.

### Changed (2026-12-29, landing)
- Level 1 of futuremake.io/jma keeps four jump-starts: the drill, the join page, the new three-clocks series, the SBRO video. SAW and ecosystem links removed. **Why:** Paul: keep the landing short, sharp, a no-brainer to join; SAW stays out of public JMA material.

### Added (2026-12-29, public channel)
- Episodes 5–7 (blurred follow-along rounds from the 12-16 session) and the GodPlay MMA4Fun&Fit talks 02 (SBRO) and 03 (body foundation model), each in two parts with English subtitles, uploaded Public. Every flagged frame of ep5/ep6 checked by eye; the private line naming the gym in talk 03 was cut before upload. **Why:** Paul: enrich the public JMA channel with edited, blurred videos; GodPlay itself untouched.

### Added (2026-12-29, raw archive)
- A private YouTube channel **JMA Raw 原片** for unedited originals, `data/youtube/raw/<slug>.json` (ContentFactory `raw: true`), its own ledger, and gate rules: a raw meta must be PRIVATE, target that channel only, and live in `raw/`; an edited episode may only target the public channel (2 planted defects added, selftest 18/18). **Why:** Paul: originals go to a private channel, edited versions to the public one.
- Episodes 3 and 4 (blurred) uploaded Public after YouTube's daily limit lifted.

### Changed (2026-12-28, YouTube privacy)
- Gym episodes 1–4 re-cut with everyone but Paul blurred (`data/youtube/jma-ep*-blurred.json`, Public), the talk re-cut without the gym hosts' names (`jma-talks-sbro-max-impact-v2.json`, Unlisted; v1 set Private), and Shorts kept Private. **Why:** Paul: "blur and go", "cut it", "keep them private". Method in `docs/YOUTUBE.md` §2 Privacy.

### Investigated / Rejected (2026-12-28, blur)
- Face-only blur (Vision found too few faces), a padded box around Paul (a close-up box is the whole frame), the largest segmentation blob (members touching Paul merged in), the largest person box (empty in most frames; a standing member beat a crouching Paul). Each failed on a contact sheet. Kept: instance masks + white-top identity + flagged frames checked by eye + hand boxes.

### Added (2026-12-28, constitution PDF)
- `docs/CONSTITUTION.pdf` (6 pages, 中文 first, then English on a new page, logo on the cover) and `scripts/make_constitution_pdf.py` (markdown → HTML → headless Chrome; `uv run --with markdown python scripts/make_constitution_pdf.py`). **Why:** Paul wants a downloadable copy for the JMA WeChat group. The markdown stays the source; only the two "below/before" pointers flip with the order. A China-reachable copy is served at futuremake.io/jma/jma-constitution.pdf.

### Added (2026-12-28, one intro for every outlet)
- `social/intro.md`: Paul's intro, verbatim (中文 + English), the one text every outlet copies; the README now opens with it, and `make check` refuses drift (selftest 16/16). **Why:** Paul: "use this as the intro in all social outlets". Carried: YouTube channel description (full English: the 1,000-character limit cannot hold both), GitHub About (it still said the retired name 欢乐武学), README. WeChat and WhatsApp group descriptions need Paul's phone.
- Investigated / Rejected: YouTube's per-language channel translation for the Chinese text (the dialog accepts it, but it did not survive Publish in 3 tries over CDP); trimming the intro to fit 1,000 characters (rewrites Paul's words).

### Added (2026-12-27, YouTube channel pipeline)
- `docs/YOUTUBE.md` (the spec: request judged and 12X bars, inventory, pipeline, metadata standard, gates, OEC, expert-panel audit) and `data/youtube/<slug>.json` (one file per video, the ContentFactory `youtube` add-on's format) + `data/youtube/ledger.json` (what went up). **Why:** Paul asked to upload all his martial-arts videos to @JoyfulMartialArts, cut to ~10-minute sections, Mandarin with English, full metadata. `make check` now gates every video file: title ends `| JMA 歡樂武道`, `~/` file paths, the start-here link with `src=yt`, ≥ 3 chapters from 0:00, safety line, no private name, no machine path (selftest 14/14).
- First upload (Unlisted): the three gym talks joined into one 13-minute episode, pauses cut, English burned in.
- Investigated / Rejected: keeping the gym's own sound on the silent sessions (its speakers play commercial songs; Whisper heard lyrics in 4 of 4 samples; Content ID would claim them) → replaced by the cleared theme-song recordings. A landscape render of the vertical phone video (black bars on both sides; rejected on sight). The YouTube Data API (unaudited projects upload private-only). gpt-4o for translation (panel suggestion; gpt-4.1 is the route).

### Added (2026-12-27)
- `brand/`: the JMA01 logo (master) plus avatars and banners for YouTube, X, the Facebook group, GitHub's social preview and link previews, all made by `scripts/make_brand.py` from the one master; the README opens with the logo. **Why:** Paul: put the JMA01 logo on every social outlet, futuremake.io/jma and the repo page.
- `hymn.styles` adds **rockpiper** (The Rock Piper 2014, CC BY-SA 3.0) and **fusion** (Steve Zwart 2025, CC BY 3.0) with `ears` keep: all five cleared versions rotate on /jma. **Why:** Paul, 2026-12-27: "rotate playing all five musics you found".
- `hymn.styles` gains **guitar** (Mark Bodino 2017, CC BY 3.0) and **electronic** (Ondrosik 2026, CC0), each with `recording` (licence per layer, https source) and `ears{by:"Paul", verdict:"keep"}`; the /jma player rotates Original → guitar → electronic. Decisions logged (rotation; yes to JMA-made singing translations). **Why:** Paul kept these two after the listening page, 2026-12-27.
- The JMA WhatsApp group is live in `data/join.json` (invite https://chat.whatsapp.com/FK9qV21W6YoDFOQcGsT2wK, decoded from Paul's QR and checked: the page names the JMA group). It sits after WeChat and before YouTube, so English readers meet a chat group first. **Why:** Paul made the group 2026-12-27.
- `data/join.json`: the source of truth for the join hub at the top of futuremake.io/jma (WeChat weekly code + YouTube live; WhatsApp, Facebook, Instagram, Discord, Telegram, LINE, KakaoTalk, 小红书, Bilibili, Douyin as open seats with no url). **Why:** Rule 1, JMA data lives here; agentic-portfolio mirrors it.
- `.github/ISSUE_TEMPLATE/host-jma.yml`: a bilingual form to host JMA on an app that has no group yet (WhatsApp, Facebook, Discord, LINE, 小红书 …) or in a city; the host agrees to the Articles (faces need parents' consent; never flood other groups). Linked from the join hub at the top of futuremake.io/jma (agentic-portfolio). **Why:** Paul, 2026-12-27: visitors should become hosts and promoters, not watchers; an empty app is an open seat, never a fake link.

### Added (2026-12-26)
- Articles v0 Preamble opens with JMA's purpose in Paul's three parts (heal, give hope, flourish in body, mind and spirit; lift taste, vision and awareness; take every martial art and sport apart to first principles, compress, and re-express); other clauses tightened to stay under 1,000 words. **Why:** Paul, 2026-12-26: JMA is much bigger than a technique or self-defense.
- Articles v0 gain four clauses from the first real case (the founder removed from a school parents' group for repeated posting): the 60-second bar covers words (II.1), guests keep other houses' rules (II.4), freedom with its price and the right to leave (III.4), no removal by one person (IV.5); case written up without names in `docs/CONSTITUTION_RESEARCH.md` §5. **Why:** a charter is the lesson of a real failure, and this one came before anyone signed.
- `docs/CONSTITUTION.md` (the Articles of JMA, v0 draft, en + 中文) and `docs/CONSTITUTION_RESEARCH.md` (why each line exists). **Why:** Paul asked for a founding charter in the US Constitution's method; a charter written while the group is days old keeps founder power, child safety and change rules explicit before the first dispute.

### Investigated / Rejected (2026-12-26)
- One long manifesto that is both charter and article: rejected; a charter people sign must fit one page, the "why" goes in a separate article (the Federalist Papers split).
- A final v1 now: rejected; the 1787 Constitution was the lesson of the failed Articles of Confederation, so v0 now, v1 after the first real dispute or 90 days.

### Decided (2026-12-25, late)
- WeChat path B (family member's personal 订阅号, Paul operates) recorded in `docs/DECISIONS.md`; `docs/STATUS.md` updated. **Why:** Paul chose B; it is free and fast, and removes the LLC paperwork blocker.

### Changed (2026-12-25, night)
- `docs/PLAYBOOK.md` §6 gains five outreach lessons (Gmail connector wraps links; compose-link length limit; read the inbox before a follow-up; friendship before fee; inner work by method). `docs/STATUS.md` records the outreach round. **Why:** each cost a resend or a near-miss today.

### Added (2026-12-25)
- `docs/CHAMPIONS.md`: the collaboration offer to champions, stage-labelled (measured method, family audience, AI coach, a curriculum chapter), with an ask ladder from taste it to build together. **Why:** Paul wants the invitation to read as a professional upgrade for them.

### Added (2026-12-25)
- `docs/SEVEN_DAYS.md`: the SBRO week (12/26 → 1/1). Daily clips Paul records, the number each day measures, and the day-7 film whose test is a rising stacking ratio. **Why:** Paul asked for a 7-day plan with a big end result, first principles, and SBRO as the way to explore.

### Changed (2026-12-25)
- MVPHO gains **V for Velocity** (Paul): train core (v0), elbow-knee (v1) and hand-foot (v2) speeds separately, then stack them (v_total = v0 + v1 + v2, relative velocities along the chain). New ladder table, a **stacking ratio** (v_total ÷ sum of stages) as the falsifiable number, and episode EP1b. `social/` post `jma-60s-test` v1 approved by Paul.

- Milestone `by` dates and tripwire dates follow AIW's 12-week reset (Day 1 = 2026-12-28): M1 2027-01-24, M2 2027-02-28, M3 2027-03-21 (week numbers unchanged).

### Added
- `social/`: the first post (`jma-60s-test`, from the live 60-second-test article, long + short form, EN + 中文), its ledger and
  policy for 12 outlets, driven by ContentFactory `syndicate`. **Why:** Paul wants WeChat to lead and every other outlet
  to follow one update, with a predict → measure → learn loop on how each channel performs.

### Added
- The join link futuremake.io/jma-join in `data/jma.json` links and the README. **Why:** the WeChat group QR expires every 7 days; invitations need an address that outlives it.
- PLAYBOOK §6 (invitations: permanent join page, business channel before DM, no false affiliation) and §7 (one-page click-through across the 3 levels). **Why:** Paul, 2026-12-24: "no need to go back up to click the 3 tags."

### Added (2026-12-24)
- `docs/VIDEO_MVPHO.md` + `scripts/mvpho_cut.py`: the MVPHO video plan. It has an evidence table per letter (M supported; P, H and O partly; head conditioning contradicted), five episodes each with an on-screen number, a laugh beat, a music cue and a safety line, and an 88 s review cut (EN and 中文) built from the 2026-12-16 footage. **Why:** Paul plans demo videos of his MVPHO lens. The research corrected two claims before filming (a short strike is more accurate but less forceful; experts read the attack sooner, they don't react faster), and the physician vetoed forehead conditioning. O follows Paul's definition: loose joints, one foot holds while one steers (Tai Chi 虚实), one hand guides while one strikes (Wing Chun).
- `docs/PLAYBOOK.md`: how a JMA piece gets made, the lessons from the first article series (evidence before drafting, safe messaging, fresh reviewers, quotes verified, description-style link text, commit identity Vercel knows, review fixes before translation). **Why:** so the next piece starts from these lessons instead of rediscovering them.
- `docs/SMART.md`: JMA's goals made SMART (the 60-second test, the science and character bridges, the teaching chain, one champion session, the front door), each with a number that can fail and a date, plus the champion-selection rubric and what each FutureMake door gives a partner. **Why:** Paul's WeChat post set the bar and the vision; he asked to make them SMART from evidence and Palo Alto's real pains before inviting champions. The named-person dossier stays owner-only, outside this public repo.

### Added (2026-12-23)
- `docs/GROUP.md`: the WeChat group strategy: which practice groups lasted or died and why, the first audience (Bay Area Chinese parents of kids 6–14, reached through church fellowships and Chinese schools), and channels with their platform rules (RedNote bans WeChat QR codes; WeChat bans share-for-reward). **Why:** Paul opened the group and asked who it is for and how it grows.

### Added (2026-12-17)
- `jma101` proof links point at the public record (`docs/JMA101.md`, new section "The card editor and voice notes") instead of ContentFactory pull requests: ContentFactory is private, so those links were 404 for every reader of futuremake.io/jma except Paul. `make check` now refuses a board link into a private repo (selftest 11/11).
- `jma101` board: the card editor now records voice notes (ContentFactory #29); its row says so and links the proof. **Why:** Paul asked to comment by voice, with voice and words aligned to the original video.
- `data/jma.json` → `jma101`: the JMA101 status board (each deliverable with a state: shipped · draft · next · yours, a bilingual line and an optional https link), shown on futuremake.io/jma; `make check` refuses an unknown state, a non-https link or a repeated id (selftest 10/10). **Why:** Paul asked for the JMA page link "when everything shipped, term by term".
- `docs/JMA101.md`: one filmed session taught at three depths (glance · explain · everything) for YouTube and RedNote, the handbook, the paid grades (attention, never access), and one channel (`@godplaylab`). **Why:** Paul filmed the first full session on 2026-12-16 and asked how to explain it without a drifting voice-over.

- hymn: only the Original (USAF Band of the Rockies, 1993) remains. Paul (2026-12-10): "fewer is better", the 12 engine-made styles sounded much worse. They passed the melody check (84-100% of beats) but that check measures the tune, not the sound; a style now returns only after Paul has listened and approved it. Demo retitled "Try it:" because it now follows the What / Why / Today glance.

- References: AIW now points at github.com/wjlgatech/AIW (renamed from all-in-worldmodel, 2026-12-10).

- Repo born (2026-12-10): `data/jma.json` moved here from agentic-portfolio `content/jma/jma.json` as JMA's only source of
  truth; `scripts/check.mjs` gate (bilingual pairs, the name 欢乐武学 / Joyful Martial Arts, retired wording, memorial
  rule, 3×3 moves, licence, milestone order, 988; selftest 8/8); `data/references.json` → generated README table
  (anyagent, AIW, rsi-os, allin-anything playbooks, song-of-songs, the website).

### Investigated / Rejected
- Keeping JMA inside agentic-portfolio: one truth, but not forkable by coaches without forking a personal website.
- YAML for the data: the website already reads JSON, and a YAML parser would be the gate's first dependency.
