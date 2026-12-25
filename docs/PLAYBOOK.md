# JMA playbook: how a JMA piece gets made (lessons as of 2026-12-24)

*Read this before writing the next article, video or invitation. Each rule was earned on a real piece; the "why" says where.*

## The one-line version
**Demo first, evidence checked, safety ruled on, a fresh reader scores it, then seven languages, then ship and click through.** Like a kata: the order matters more than any single move.

## 1. Before writing
- **One question per piece**, named at the top, plus what it does *not* answer (with a link to the piece that does).
- **Run the claims past evidence before drafting.** Use one research agent with an output contract: citation, a DOI actually opened, the exact number, and a verdict of SUPPORTED / PARTLY / CONTRADICTED / UNKNOWN. *Why:* MVPHO's "inch punch is stronger" and "body not brain" both came back PARTLY or CONTRADICTED. Finding that before filming is cheap; after posting it is costly.
- **Never type a DOI or PubMed ID from memory.** *Why:* PMID 26061834 was a different NEJM paper. Verify through Crossref or Europe PMC.

## 2. While writing
- **Say comparisons the way the study ran them.** A trial compares a trained group with a comparison group. Write "5.2% vs 9.8% in the comparison group", never "fell from 9.8% to 5.2%".
- **Safe messaging around suicide:** give the age range and source; never put the number next to a claim that your thing prevents it; add a hope line and the 988 crisis line.
- **No real business as a foil.** Give a price range, not "this gym charges $200".
- **Never patronise the people you invite.** "A belt proves what you did. A drill passes on how you did it." beats "belts end up in glass cases".
- **Quotes go in `<span data-verbatim>`, are listed in `quotes.yml`, and pass `--verify-quotes`.** If a page stops carrying the words, paraphrase instead.
- **"Read next" link text is a description, not a bare English title.** *Why:* the Korean translator kept the English titles and failed the coverage gate.
- **The invitation answers the agent's questions:** when, where, who pays, how to say yes, and what happens if nobody does (a tripwire).
- **Fun is a requirement:** setup → misdirection → payoff, at least once per piece. Fresh reviewers scored S5 at 2/5 until the jokes were real.

## 3. Review
- **Two fresh reviewers, never the writer.** Use the 5-S rubric plus integrity, each row backed by a quoted line. Fix every blocker, then re-review.
- **Check the reviewer too.** A reviewer once "corrected" ICAT to non-randomised; the abstract says stepped-wedge randomised. Keep a claim when the source says so.

## 4. Video
- **Start from the footage you have.** The 2026-12-16 clips already covered M and O. A review cut from real footage plus TO-FILM cards beats a storyboard.
- **The physician has a veto.** No head conditioning, ever. Kids copy.
- **Put a number on screen in every episode** (hit count, balance losses, heart rate). Fighters respect data.
- **Original or licensed music only.** The build script synthesises a placeholder bed; the final sound waits for Paul's ear.
- **Footage with bystanders stays private** until the blur and posting decision is made.

## 5. Shipping (agentic-portfolio)
- `npm test` must be green; regenerate in this order: build-saw → translate (gpt-4.1, 6 languages) → scripture-i18n → series-nav → site-nav → build-site-graph → site-nav → build-engagement → translate-site.
- **Commit as the GitHub account Vercel knows** (`wjlgatech@gmail.com`). *Why:* a commit signed with another email got "Deployment was blocked", and fixing it cost a second PR.
- After merge: curl every outbound link, probe from China (≥ 5/6), and click through each page in a browser.
- Cost of one 3-part series × 6 languages, translated twice after review: about $12–18 on gpt-4.1. **Get the review fixes in before the first translation** to halve that.

## 6. Invitations
- Articles first, invitations after, and the invitation carries the live links.
- Gmail **drafts only**; nothing is sent until Paul has read the exact text and says send.
- The dossier about named people stays owner-only.
- **A WeChat group QR code dies after 7 days; an invitation must outlive it.** Send the permanent page futuremake.io/jma-join
  (agentic-portfolio `public/play/jma-join.{html,json}` + `jma-join-qr.png`), which shows this week's code and, past
  `valid_until`, a 15-minute booking instead of a dead code. Each week, replace the PNG and `valid_until` together.
- **Look for the published business channel before writing a DM.** Chinese public figures put a 商务合作 email or an
  agent's WeChat ID in their verified Weibo bio (most did, 2026-12-24); write there first, organisation routes only.
- Say where JMA is (Palo Alto, Silicon Valley), never an affiliation it lacks (no "Stanford-based").
- **An email with a link never goes through the Gmail connector.** It rewrites every link into a `google.com/url?q=…`
  redirect (plain text, HTML and drafts alike; 4 RAW tests, 2026-12-25), and google.com does not open in mainland China.
  Send from Gmail's own composer (a prefilled `view=cm` link, Paul presses Send), then read the sent copy and grep for
  `google.com/url`. *Why:* 7 invitations to Chinese champions went out with dead links and had to be resent.
- **A prefilled Gmail link breaks past ~8,000 characters** ("Bad Request"). Chinese triples when URL-encoded, so a
  letter over ~1,400 Chinese characters gets a button that copies the text and opens compose with To + Subject only.
- **Read the inbox before every follow-up.** A team had already said no when our follow-up went out; a short thank-you,
  sent the same hour, kept it gracious.
- **Lead with friendship, not a fee, and honour the answer.** Offer a short call at our cost, state that there is no fee
  budget (travel "possible, not promised"), leave commercial work for later. When a team says no twice, stop: re-open
  only with something real to show (a class video), months later.
- **Inner work is said by method, never by person:** randomised sites, blinded analysis, outcomes fixed in advance,
  negative results reported, independent labs; hypotheses, not claims. The founding member approved the wording.

## 7. Page flow (futuremake.io/jma)
- Three levels, ONE page: a **Keep going** button ends Level 1 and Level 2 and opens the next level right where the reader
  is (hint-kit v1.3: a level button outside the switch opens its level in place; `data-level-max` hides it once used). The
  1·2·3 switch stays pinned. Paul, 2026-12-24: "no need to go back up to click the 3 tags." Gate: agentic-portfolio
  `scripts/test-jma.mjs` (`data-jma-more`).
