# Canary demo video: script and edit list

**Length:** about 2 minutes (about 290 spoken words at a relaxed pace).
**For:** LinkedIn (native upload, with captions on) and the README.
**Footage:** seven silent 1080p clips in `docs/demo/clips/`, recorded 2026-11-25 from https://canarybank.streamlit.app. Record your voiceover on top.

Times are in and out points in each clip (seconds, approximate; nudge by eye). Read the narration aloud once with a timer and trim words rather than speeding up.

---

## 1. Hook (0:00–0:15)
**Clip:** `1_hook.mp4`, 3 → 18. Home page: the pixel canary and the CANARY title, then at about 8 s the cursor glides to the search box.

**Narration:**
> In March 2023, Silicon Valley Bank lost forty-two billion dollars in deposits in a single day, and failed. The warning signs were in its public filings months earlier. So I asked: could a model built only on public data have caught it?

## 2. What Canary is (0:15–0:35)
**Clip:** `2_search.mp4`, 12 → 32. The cursor clicks the search box, types "silicon valley" (about 16 s), clicks Search (about 20 s), and SVB's page opens with "Building Canary's report on Silicon Valley Bank".

**Narration:**
> This is Canary. Every quarter, it reads the FDIC call report of every insured bank in the US and ranks each bank by its risk of failing within a year. Behind it is a pipeline on AWS, S3, Athena and dbt, and an XGBoost model trained on 2001 to 2014 and tested once, on 2016 to 2024.

## 3. The result, and the honest miss (0:35–1:00)
**Clip A:** `3a_watchlist.mp4`, 5 → 24. The watchlist page shows "21 of 29". The cursor clicks TOP 1% (about 14.5 s), TOP 5% (about 18 s), then back to TOP 2% (about 21.5 s), and the caught and false-alarm numbers change.
**Clip B:** `3b_4_svb_2023.mp4`, 6 → 20.5. The 2023 page: the cursor traces SVB's risk line, which never reaches the dashed watchlist line, then rests on "#3,494 riskiest of 4,773 banks".

**Narration:**
> On those test years, it caught 21 of 29 failing banks, usually nine to twelve months early, and it ranked banks better than the classic Texas ratio. *(cut to clip B)* But it missed SVB. Right before it failed, the model rated SVB safer than most banks.

## 4. Why it missed (1:00–1:20)
**Clip:** `3b_4_svb_2023.mp4`, 20.5 → 41. The page scrolls to the bond-loss chart. The cursor traces the orange line up to nearly 100%, points at "Bond losses vs. equity 98.1%", then at "What pushed the rating" and the yellow note ("…Canary still rated it safer than most banks").

**Narration:**
> The model learned from the 2008 crisis, when banks failed on bad loans. SVB's loans were fine. Its bonds lost about all of its equity, and most of its depositors were uninsured. The model had almost never seen that, and the run took a day, faster than quarterly data can see.

## 5. The AI agents (1:20–1:45)
**Clip A:** `5a_agents_report.mp4`, 7 → 36, **sped up about 2x** (about 14 s on screen). The cursor clicks Silicon Valley Bank, and the pixel agents build the report: gathering the numbers, the rule check, two AI helpers, the fact checker, then "Report ready!". Optional: 41 → 56 at normal speed shows the full memo opening and scrolling (Summary, Warning signs, Score history), if you have time.
**Clip B:** `5b_ask_canary.mp4`, 8 → 19, then **cut** the wait to 37 → 50. The cursor opens Ask Canary (bottom-left), types "Why wasn't Silicon Valley Bank flagged?" and sends it. After the cut, the answer appears. **Zoom in on the chat panel** (left side of the frame) so the answer is readable on a phone.

**Narration:**
> For a hundred banks, three AI agents built on Claude write a risk report: one reads trends, one compares peers, one writes the memo. Code checks every number against the bank's real data and rejects anything it can't trace. *(cut to clip B)* And Ask Canary answers questions the same way, with checked numbers only.

## 6. Close (1:45–2:00)
**Clip:** `6_close.mp4`, 7 → 28. The cursor clicks Home and the page scrolls to the overview cards (21 of 29, 4 quarters, 0.90, 98.3%) and "Research tool, not financial advice". End on a title card: **canarybank.streamlit.app** and **github.com/vfabuluje/Canary** (the browser's address bar isn't in the footage).

**Narration:**
> Canary is a research tool, not financial advice. The lesson for me: a model is ready for the last crisis, not the next one. It's live at canarybank.streamlit.app, and the code is on GitHub.

---

## Editing notes
- **Clip ends:** every clip has a few still seconds at the start and end; the in and out points above already skip them.
- **Section 3B and 4 are one clip** (`3b_4_svb_2023.mp4`); split it at about 20.5 s. It has an invisible 2.4 s cut at 32.6 s (the cursor is still during it).
- **Ask Canary's wait:** the real answer took about 20 s. Keep a second or two of the "thinking" state so it reads as live, then cut.
- **Voiceover:** record in a quiet room, phone or laptop mic close to you. One take per section is easier to fix than one long take.
- **LinkedIn:** most people watch muted, so turn on captions. Put the link in the post text, not only in the video.
- **README:** a video file over 10 MB won't upload into a README. Use a short GIF in the README and link to the full video (LinkedIn or YouTube).
