# YouTube @JoyfulMartialArts: from phone footage to a channel people join

Status: v1 spec, 2026-12-27. Owner of direction and taste: Paul. Owner of everything mechanical: the agent.

## §0 · The request, judged

**Asked (Paul, 2026-12-27):** use ContentFactory's tools to upload all his martial-arts videos to the JMA channel,
after (1) cutting the low-signal parts into sections of about 10 minutes, (2) English subtitles where he speaks
Chinese, (3) full metadata (summary, section key points, related pages and articles, whatever a strong video
carries), (4) a channel description and the JMA01 logo.

**What is weak in it, said plainly**

1. **"Upload everything" optimises the wrong number.** A channel is judged per video by YouTube's viewers: a weak
   first upload trains the algorithm that the channel is weak. The goal is not files uploaded, it is people who
   arrive from a video and **join** (the join hub's ladder: join → hello → bring a friend → host).
2. **"Low signal" means two different things.** In a talk it is silence, false starts and fillers (cut by speech).
   In the silent training footage (81 + 16 + 4 minutes, nobody talks) it is rest, walking and phone handling (cut by
   motion). One cutter cannot do both; the plan uses two.
3. **"About 10 minutes" is a container, not a goal.** A 10-minute episode of a person hitting a bag holds no
   stranger. Every episode needs a hook in the first 15 seconds and a reason to stay: the what · why · how cards
   already written for each drill (`docs/JMA101.md`) do that job.
4. **No signal loop was asked for.** Without a measured number the channel cannot learn which video works.

**The 12X, defined so it can fail (computed by 2027-01-26 from YouTube Studio and the join hub beacon):**

| Number | Bar by 2027-01-26 | Source |
|---|---|---|
| Videos live, each passing the metadata gate below | ≥ 8 | `data/youtube.json` + `scripts/check.mjs` |
| Average view duration on long videos | ≥ 35 % | YouTube Studio → Analytics |
| Clicks from YouTube to futuremake.io/jma (`?src=yt`) | ≥ 30 | pulse beacon (`jma-join-*` with `src=yt`) |
| Subscribers | ≥ 100 | Studio |

Tripwire: if average view duration < 20 % on 2027-01-10, the cut is too long or too slow; re-cut the next batch to
6 minutes before uploading more.

**Decisions only Paul can make** (asked once, with a default the agent uses until he answers):

- **Visibility.** Default: public for every video that passes the gates (his ask was "upload"), each listed in the
  report with a one-line note so he can flip any to private in one click.
- **Name in the logo.** The logo reads "JMA 追馬"; the decided Chinese name is 歡樂武道. Default: keep both (the logo as
  drawn, 歡樂武道 in every title and description) until Paul says which is the name.
- **Faces of other people.** Gym-goers appear small in the background of the 12-16 session. Default: fine for a public
  gym; anyone recognisable and close is blurred. Children: never without parental consent (Articles I).

## 1 · Inventory (what exists on 2026-12-27)

| Source | Length | Speech | Becomes |
|---|---|---|---|
| Gym talk, 3 phone files (2026-11-17/18) | 3 × 5 min | Paul, Mandarin | 1 episode (~10 min): EN subtitles burned in, zh + en caption tracks |
| 12-16 session `IMG_8326` + `IMG_8327` (foam roller) | 81 + 16 min | none (gym speakers play songs) | 4 vertical episodes (~10 min each), cut by motion, EN cards burned in; gym sound replaced by cleared theme-song recordings |
| 12-16 session `IMG_8328` (`jma101-fun`) | 4 min | none | 1 video, already rendered with cards |
| Hotel shadowboxing `IMG_7466` | 3.6 min | none | 1 Short (≤ 3 min) |
| JMA101 shorts (6, en + zh renders) | < 1 min each | none | **not uploaded** (Paul, 2026-12-27: long episodes only). Three went up Private before the stop; they stay owner-only until Paul says delete |
| GodPlay MMA talks (on @godplaylab) | — | — | not re-uploaded; linked from descriptions instead (no duplicate content) |
| MVPHO review cut v0 | 88 s | — | not uploaded: still waiting for Paul's eval |

Footage stays out of git (as in `docs/JMA101.md`). Finished files live in `~/Movies/JMA-youtube/`; each video's
metadata is one file `data/youtube/<slug>.json` (the ContentFactory `youtube` add-on's format, file path written
`~/…`), and `data/youtube/ledger.json` records what went up (url, id, visibility, time). `make check` gates both.

## 1b · Two channels: edited in public, originals in private

Every source goes two places (Paul, 2026-12-29): the **unedited original** to the private channel **JMA Raw 原片**
(`UCqLFG0-ujOD4Fp0nZe2Tz2A`, every video PRIVATE, metadata in `data/youtube/raw/`, `raw: true`), and the **edited**
version (cut, subtitled, blurred where others appear) to the public @JoyfulMartialArts. GodPlay's own uploads are
left as they are; their originals and JMA edits are added here. The gate refuses a raw video that is not PRIVATE or
points at the public channel. Studio acts as the browser's active identity: switch to the target channel
(youtube.com/channel_switcher) before uploading, or Studio answers "you don't have permission". Videos over 15 min
need the channel phone-verified.

## 2 · Pipeline (ContentFactory tools first; one new piece per gap)

| Step | Talk (speech) | Silent session (motion) |
|---|---|---|
| Find low signal | `cut` + `polish edges` on the Whisper words: silence > 0.6 s, fillers, restarts | motion energy (ffmpeg frame difference, 2 per s): stretches below the floor for ≥ 8 s are rest |
| Cut | keep the spoken plan; joins ≤ 0.25 s pause | drop rest; a held stretch (mat holds) keeps 20 s, then 4× with an on-screen "4×" |
| Sections of ~10 min | by topic (transcript) | by drill card boundaries (`cards/jma-*.cards.json`) |
| Words on screen | Whisper zh (local, mlx large-v3-turbo) → English by gpt-4.1 → EN burned, zh + en `.srt` uploaded | the what · why · how cards: EN burned, zh `.srt` uploaded |
| Sound | speech kept, −14 LUFS | **gym sound dropped**: the gym's speakers play commercial songs (Whisper heard lyrics in 4 of 4 samples), which YouTube's Content ID would claim; replaced by 2–3 of the five cleared theme-song recordings (`data/jma.json` `hymn.styles`), crossfaded, −16 LUFS, credited in the description |
| Privacy | the gym hosts' names are cut from the talk (gate: `PRIVATE_NAMES`) | **only Paul stays sharp; everyone else is blurred** (Paul's call 2026-12-28: "blur and go"). ContentFactory `privacy_blur`: Apple Vision draws one mask per person per frame; Paul is the person wearing white (his top all session) or the one overlapping his last mask, and every face that is not his is boxed out. The automatic pass misses a member who walks close to the camera or merges into Paul's mask, so a second pass flags every frame where the kept person is large but not white, a human checks each flag on a contact sheet, and real leaks get hand boxes (`blur/epN.override.json`, kept beside the footage, not in git; the whole frame blurs while a member passes near the lens) |
| Frame | vertical 1080×1920 as shot | vertical 1080×1920 as shot (a first landscape render put the phone video in black bars; rejected on sight) |
| Upload | ContentFactory `youtube upload` (Studio's own dialog over CDP in the signed-in debug Chrome, port 9222), Unlisted first | same |

## 3 · Metadata standard (every video, gated)

- **Title:** the subject first, ≤ 70 characters, then `| JMA 歡樂武道`. Never a clickbait claim (no "deadly", "secret").
- **First two description lines** (what shows before "more"): what you will be able to do after watching, then the
  link `https://futuremake.io/jma?src=yt`.
- **Chapters:** `0:00` first, ≥ 3 chapters, each ≥ 10 s; one per section, each with its key point in one line.
- **Key points:** one line per chapter (the card's *why*, or the talk's claim).
- **Links block:** start here (/jma), join the group (/jma-join), the open playbook (GitHub), the related article(s)
  on futuremake.io, the full session or the Short's parent episode.
- **Safety line** on every training video: train within your range; stop on pain; JMA is not medical advice.
- **Credits:** music and any CC material by name and licence.
- **Hashtags:** exactly 3 (`#JMA #MartialArts #SelfDefense`, or `#Shorts` first on a Short).
- **Tags:** ≤ 500 characters in all (YouTube's limit; about 15 tags), bilingual (e.g. `martial arts for beginners`, `自卫`, `太极`, `boxing drills at home`).
- **Settings:** not made for kids; category Sports; video language set; caption tracks uploaded; added to a playlist.
- **Pinned comment (drafted, Paul posts):** one question that invites a reply (`Which drill will you try first?`).

## 4 · Gates (nothing uploads red)

Machine homes: `youtube check` in ContentFactory (title, hook, link, chapters, hashtags, tags, safety line, length,
links 200, file exists) and `make check` here (every `data/youtube/*.json` keeps the JMA shape: title ends
`| JMA 歡樂武道`, `~/` file paths, the start-here link with `src=yt`, no private name). Rows 2, 4 and 5 below are
partly manual today; each says so.

1. Cut gate: the output's measured length matches the cut list ± 1 s (ffprobe); no join lands mid-word (talk).
2. Words gate: every subtitle cue is ≤ 42 characters per line, ≤ 2 lines, on screen ≥ 1 s; EN cues exist for every
   zh cue. Reading speed ≤ 17 characters per second is the target; measured on the talk after holding each cue until
   the next: 87 of 387 cues are faster (Mandarin is dense). Manual today; next fix splits the long cues.
3. Metadata gate: every field above present; chapter timestamps strictly increase and fall inside the video; every
   link in the description answers 200.
4. Safety gate: no child's face close up; no claim of guaranteed protection or healing.
5. After upload: the video page answers, the title, length, tag count and visibility are as sent (read back from the
   watch page over CDP). Caption tracks (zh + en `.srt`) are not uploaded by the tool yet; English is burned in.

## 5 · Observe · Evaluate · Control

- **Observe:** per video, views, average view duration, click-through, subscribers gained (Studio, day 1 / 7 / 28)
  and clicks to /jma with `src=yt` (beacon).
- **Evaluate:** the bars in §0, read on 2027-01-10 (tripwire) and 2027-01-26 (verdict).
- **Control:** feedforward = the gates above run before every upload; feedback = the tripwire re-cut, and the next
  batch copies the best video's first 15 seconds and title shape.

## 6 · Expert panel (2026-12-27)

Five roles (YouTube growth strategist, martial-arts coach, subtitle/translation editor, video editor, rights and
safety reviewer), 4 rounds, score spread 2 → 1, 23 issues merged, 21 consensus fixes; blind judge 8.50 → 8.58.
Hand audit of the fixes:

| Fix | Verdict |
|---|---|
| Unlisted first, Paul spot-checks, then public | adopted (default visibility) |
| Soft zh + en caption tracks; burn-in only on Shorts | half: the talk burns EN for phone viewers with sound off; `.srt` tracks kept for upload once the tool drives Studio's subtitle dialog |
| Blur recognisable background faces | adopted, then widened: the dense check on 2026-12-28 found members close and sharp in every episode, so everyone but Paul is blurred (Pipeline · Privacy) |
| Reading speed ≤ 17 CPS | adopted as the target, measured honestly (row 2) |
| Verify after upload, retry on failure | adopted (read-back; the ledger skips what is already up) |
| First 15 s hook check | adopted: the description's first line and the first chapter carry the promise |
| Data API instead of Studio over CDP | rejected: an unaudited API project's uploads are locked private and it needs an OAuth app |
| Translate with gpt-4o instead of gpt-4.1 | rejected: gpt-4.1 is the standing translation route (and passed the name/term glossary) |
