# MVPHO video series: script, shot list and the review cut

*Updated 2026-12-25 (V for Velocity added: Paul, 2026-12-25). The plan for Paul's demo videos. A cut built from the 2026-12-16 footage already exists (see "The review cut").*

## In one breath

Think of your body as a whip. The handle is your hips and shoulders, the middle is your elbows and knees, the tip is your hands and feet. **MVPHO** is five letters for how that whip works (V joined on 2026-12-25):

| Letter | Plain picture | Precise claim | What the evidence says |
|---|---|---|---|
| **M**: Momentum | The whip cracks because the handle moves first | Fast strikes and throws build speed in order: hips and trunk first, the hand last. Scientists call this proximal-to-distal sequencing. | **Supported.** Putnam 1993 (*J Biomech*, doi:10.1016/0021-9290(93)90084-r). Wing Chun punches show the same order of peak speeds even when every segment starts together (Fuchs 2018, doi:10.1080/14763141.2017.1365928). |
| **V**: Velocity | Learn each part of the whip alone, then let the speeds stack | **Train each velocity separately, combine them in use.** First the core drives (v0: hips and trunk), then elbows and knees (v1), then hands and feet (v2). In a real strike they accumulate: **v_total = v0 + v1 + v2 + …** Precisely, the tip's speed is the sum of each segment's speed *relative to the one before it* (vectors, so the directions must line up). | **Supported, with one condition.** Relative velocities add along a linked chain (rigid-body kinematics), and throwing studies show tip speed built from trunk, upper arm and forearm contributions (Putnam 1993; Hirashima 2008, doi:10.1016/j.jbiomech.2008.06.014). The condition is **timing** (that is M): each part must peak as the one before it slows. Late or early, part of the sum is lost. |
| **P**: Precision | Throwing paper into a bin from 10 inches vs 10 feet | A fixed aiming error misses by more the farther the target is. Going faster makes the miss bigger (the speed–accuracy trade-off). | **Partly.** The trade-off is real (Freeston 2015, doi:10.2466/25.30.PMS.121c13x4). **But a short strike hits with less force than a long one, every time** (Bolander 2009, PMC3879635). So say "more accurate, less wind-up: that's the trade", never "the inch punch is stronger". |
| **H**: Hardness | A stacked tower stands; a bent one folds | "Hard" is mostly **alignment**: force that runs straight through the bones. Bone also gets stronger under small, regular loads. | **Partly.** Bone adapts to a few impacts a day (Umemura 1997, doi:10.1359/jbmr.1997.12.9.1480; Turner 1998). Microfractures are the **injury**, not the training (Hoenig 2022). **Head conditioning is contradicted**: repeated head impacts damage the brain in proportion to how many there are (Lipton 2013, doi:10.1148/radiol.13130545; Mackay 2019 *NEJM*, doi:10.1056/NEJMoa1908483). |
| **O**: Oscillation | A dancer who never plants both feet | Loose joints (head, shoulders, waist, elbows, knees). **One foot holds, one foot steers** (Tai Chi 虚实: rarely both feet loaded). **One hand guides, one hand strikes** (Wing Chun). Together they turn his push into your next move. | **Partly.** Experts are not faster on raw reaction time. They **read the attack earlier** from the opponent's body (Mori 2002, doi:10.1016/s0167-9457(02)00103-3). So the speed is trained perception plus practised coordination, not "body instead of brain". |

**How V is trained (the ladder).** One stage at a time, each with its own number, then stacked:

| Stage | Drill (no partner) | Measured |
|---|---|---|
| v0 core | hip-and-trunk turn with arms folded, a light stick across the shoulders; the stick's end is the speedometer | stick-end speed (phone slow-mo, 240 fps, tape mark on the stick end) |
| v1 elbow · knee | trunk still (back against a wall), elbow strike to a hanging towel; knee lift to a held pad | towel or pad speed |
| v2 hand · foot | elbow fixed on a table, flick the hand; seated snap kick from the knee | fingertip / toe speed |
| stack | the full strike: v0 → v1 → v2 in one motion | tip speed, plus the **stacking ratio** = v_total ÷ (v0 + v1 + v2) |

The stacking ratio is the new number in the series: below 1 is speed lost to bad timing; training should push it toward 1. It also makes the claim falsifiable: if the ratio does not rise with practice, the ladder is not working.

The motto under all five letters: **to maximise impact and calling is to minimise cost and weariness.**

## §0 The request, judged

1. **What Paul asked for:** demo videos of MVPHO using moves from MMA, taekwondo, jiu-jitsu, Wing Chun and Tai Chi, plus swimming, climbing, soccer and basketball. Take each move apart and rebuild it from first principles. Add narration and emotional music, all shaped by a debate among a choreographer, a stunt director, a UFC-level coach and a film director.
2. **What's weak in it:**
   - **Forehead conditioning has to go.** The skull adapts; the brain behind it does not. Kids copy what they see.
   - "The inch punch is stronger" is false; it is only *more accurate*.
   - "Body, not brain" overclaims; experts *read* the attack earlier.
   - Nine sports in one video is a tour, not a lesson.
3. **The 10X, defined so it can fail:** by **2027-01-31**, Episode 2 is filmed and posted with an on-screen hit count, and the counts are real. Then ≥ 3 people outside the family repeat the test and send their counts. Fewer than 3 means the test is too hard to copy; simplify it.
4. **Decisions only Paul makes:** listed at the end.

The debate was a **simulated panel of invented roles**, not real people: a choreographer, a stunt director, an MMA coach, a film director, and a sports doctor holding the safety veto. The doctor vetoed the forehead, and the panel agreed on the plan below.

## The review cut (already made, from real footage)

**`mvpho-review-cut-v0`** runs 88 s (English) or 92 s (中文), vertical 1080×1920. It is built from the 2026-12-16 session at the Mountain View gym:

| Time | Letter | Footage (from `shorts/src/`) | Caption (EN / 中文) |
|---|---|---|---|
| 0:00 | Title | card | MVPHO · one body, four letters |
| 0:05 | M | `4-chain` 0–13 s, bag punches from behind | hip > shoulder > fist, like a whip / 胯 > 肩 > 拳，像甩鞭子 |
| 0:18 | M slow | `4-chain` 4–7 s at 0.4× | the back pocket turns first / 看后裤兜：它先转 |
| 0:26 | M level 2 | `6-ground` 16–27 s, knee into the box stack | knees carry what the floor sends |
| 0:37 | P | **TO FILM** card (Episode 2) | 10 inches vs 10 feet, count every hit |
| 0:44 | H | `2-centre` 0–10 s, low wide base | hard is a shape, not a callus |
| 0:54 | H | **TO FILM** card + safety line | NEVER STRIKE YOUR HEAD / 永远不要用头去撞 |
| 1:00 | O | `1-timing` 0–12 s | loose joints · one hand guides, one hand answers |
| 1:12 | O | `5-yield` 0–12 s | one foot holds, one foot steers / 一脚实，一脚虚 |
| 1:24 | End | card | max impact & calling = min cost & weariness |

- **Narration** is a temporary computer voice (Samantha / Tingting); Paul re-records it.
- **Music** is an original 90 BPM pulse synthesised in the build script, so there is no licence question. It is a placeholder for Paul's ear (see "Fewer, better").
- **Files:** `~/Movies/JMA-2026-12-16-movement-mv/mvpho/mvpho-review-cut-v0.{en,zh}.mp4`.
- **Rebuild:** `python3 -I scripts/mvpho_cut.py en|zh`. The segment list is the data at the top of that script.
- **Private until Paul decides on bystander blur:** other gym members appear in the background, and the posting decision in [STATUS](STATUS.md) still applies.

## The five episodes (≤ 90 s vertical each; one 4-minute long cut stitches them)

Every episode has the same shape: **demo first (no talk for 10 s) → the number on screen → one sentence of theory → the safety line.** Music: one original 4-note motif across the series. It cuts to silence about 0.5 s before each impact and lands on the downbeat.

### EP1 · M · "The Whip"
- **Moves:** basketball chest pass, soccer instep kick, taekwondo roundhouse to a pad, freestyle pull on land. Four sports, one chain.
- **Number:** tape dots on hip, shoulder, elbow and wrist; film at 240 fps; Kinovea shows the dots peaking in order. Then mark where a soft ball lands from an arm-only pass vs a whole-body pass.
- **Shots:** (1) "T-rex" arm-only pass, wide · (2) whole-chain pass · (3) slow-mo with the dots · (4) roundhouse, same dots · (5) swim pull · (6) tape marks on the floor.
- **Laugh:** a huge wind-up and a dramatic face, then the ball dribbles 3 feet. Cut to the chain version: the ball hits the far wall.
- **Music:** about 90 BPM; one layer joins per body level.
- **Safety:** "Soft ball, open space."
- **Honesty line:** "Scientists found this in throwing decades ago. JMA just names it for your body."

### EP1b · V · "Add the Speeds" (filmed in the same session as EP1)
- **Moves:** the three ladder drills above, then the full strike to a hanging towel.
- **Number:** the three stage speeds on screen as bars that stack, then the real full-strike bar next to the sum; the gap is "speed lost to timing". Same 240 fps phone and tape dots as EP1.
- **Laugh:** all three stages fired at once with no order: arms and legs everywhere, towel barely moves. Then in order: the towel snaps.
- **Safety:** "Towel, not a face. Warm up first."
- **Honesty line:** "Speeds only add when each part fires in turn. That timing is the M."

### EP2 · P · "10 Inches vs 10 Feet" (**film this one first**)
- **Moves:** Wing Chun short punch vs a long jab. The bridge is a layup vs a half-court shot.
- **Number:** a sticky-note dot on a pillow hung in a doorway; 20 strikes from each range; a live hit counter on screen. Then the trade-off card: *"Closer = more accurate, less wind-up. That's the trade."*
- **Shots:** (1) paper ball into a bin from 10 feet · (2) long-jab counter · (3) short-punch counter · (4) 240 fps close-up of the fist arriving at the dot · (5) split-screen tally · (6) his face.
- **Laugh:** five confident misses at the bin, then he walks up and drops the ball in. Deadpan: "Precision."
- **Music:** about 70 BPM, sparse; one pluck per hit, a muted thud per miss.
- **Safety:** "Pillow, not people."
- **Why first:** one person, one phone, near-zero cost. The yes/no count can't be argued with. It tests the claim most likely to be challenged, honestly.

### EP3 · H · "Hard Is a Shape, Not a Callus"
- **Moves:** Wing Chun vertical fist, palm heel (Tai Chi), an elbow frame from MMA. The climbing tie-in: fingers adapt slowly, so climbers who rush get hurt.
- **Number:** a fist or palm held against the wall while the partner pushes slowly, bent wrist vs aligned wrist. Count holds out of 10.
- **Shots:** (1) bent wrist folds · (2) aligned wrist holds · (3) a line drawn through the bones · (4) palm heel · (5) elbow frame · (6) card.
- **Laugh:** a sweaty, drum-heavy "conditioning montage" starts; a red **DOCTOR SAYS NO** stamp lands; the record scratches. He politely presses a pillow.
- **Safety:** "Never strike your head. Adults: slow, progressive training with a coach. Kids: structure only." No conditioning routine is shown on screen.

### EP4 · O · "One Foot Holds, One Foot Steers"
- **Moves:**
  - Tai Chi push hands (虚实: one foot full, one foot empty)
  - Wing Chun sticky hands (one hand guides, one hand strikes)
  - the jiu-jitsu hip escape
  - a basketball pivot (one foot planted, one foot free: the same idea, in a sport every kid knows)
  - a soccer one-touch redirect
- **Number:** 60 s of random pushes from the partner, done twice: first "push back", then "redirect". Count balance losses, and show heart rate from a watch. "Minimise cost and weariness" becomes a number.
- **Shots:** (1) the shoving match · (2) the redirect version · (3) heart-rate overlay · (4) the pivot · (5) the one-touch · (6) partner flops gently onto a couch cushion.
- **Laugh:** both push as hard as they can, faces red, nobody moves. He steps aside; the partner keeps walking out of frame. Hold the empty frame.
- **Music:** a waltz feel (3/4) for circles; each redirect lands on beat 1.
- **Safety:** "Slow pushes, soft landing, no throws."
- **Honesty line:** "Experts aren't faster. They see it sooner." (Mori 2002)

### EP5 · The full sentence · "The Best Hit Is the One You Don't Throw"
- **Moves:** open-palm fence and calm words first, then step off the line (O), aligned palm (H), short range (P) and the full chain (M), finished on a pad the partner holds.
- **Number:** the four earlier counts on one card, plus "fights avoided: 1".
- **Laugh:** he sets up a huge strike; the partner says something; he answers "…fair point"; they shake hands.
- **Music:** the motif resolves, with a warm swell on the handshake, not the strike.
- **Safety:** "Calm first. Practise with a teacher."

## Shooting kit (all cheap)
- A phone on a tripod, **at 90° to the movement**, with a ruler in frame for scale, at the highest slow-motion rate.
- Free **Kinovea** to track the tape dots. A 2D phone app agreed with 3D motion capture for punches (r = 0.96–0.999; Skalski 2025, doi:10.3390/s25113270). Kinovea is valid within 5 m (Puig-Diví 2019).
- Optional: free **PhyPhox** on a phone taped to the bag to read average speed (Pezenka & Wirth 2025).
- A pillow, sticky notes, a paper bin, a soft ball, coloured tape, a watch with heart rate.

## Safety red lines (do not film, at any age)
1. No head or forehead conditioning, on camera or off.
2. No knuckle or bone "micro-fracture" routines for children.
3. No full-force strikes to anyone's head.
4. Show low-dose loading if conditioning comes up at all: bone responds to a few impacts a day.

## Fewer, better
The music, the voice and the final look are judged by ear and eye, so they ship only after **Paul's eval**. Record each verdict here as `ears: {by, at, verdict}`. No menu of passable versions.

## Decisions only Paul makes
1. **Drop forehead conditioning** and rescope H to structure, with conditioning for adults only and never shown as a routine (recommended: yes).
2. Who the partner is, and whether his sons appear (needs consent and a "don't copy" card).
3. Music: compose, commission or license. The synthesised pulse is a placeholder.
4. How visible the faith is: a closing line, a verse card, or values only.
5. "Theory" or "lens"? Recommended: **lens**. Pros will hold you to the word "theory".
6. Bystander blur and posting for the 2026-12-16 footage (already open in STATUS).
