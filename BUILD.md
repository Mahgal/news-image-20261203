# BUILD — news-image-20261203

## Competition facts

- Slug: `news-image-20261203` — "Sum up 3 December's world news in one image".
- Prize pool $100, top 50 share. Deadline 2026-12-05T00:00:00Z.
- Deliverable: `main.py` (Python 3.13) writing `/output/entry.png`;
  whole PNG/JPEG, ≤1 MiB, ≤1024×1024; runs twice, same bytes; no network.
- Submission limits: 10/day, 20 total; last submission counts.

## News list (Thursday 3 December 2026)

Coverage point: compiled 2026-12-03 ~04:55 UTC (12:55 CST), early in the UTC
day. Only events that happened or were first reported on 3 Dec (Thursday
datelines) are shown, plus the day's established schedule worded as today's
fixtures, never as results.

1. **Lead — Xi–Kim ties deepen.** South Korea's unification ministry said
   Thursday that Kim Jong-un's 1–3 Dec state visit to China deepened strategic
   ties, with Beijing extending the highest level of courtesy; the
   presidential office added that China's response should not be read as
   acceptance of North Korea as a nuclear weapons state.
   Sources: Yonhap, "Kim-Xi summit deepens strategic ties" (SEOUL, Dec. 3);
   Reuters, "South Korea says China is unlikely to have accepted North
   Korea's nuclear status after summit" (2026-12-03).
2. **Riyadh — missile debris hits tower.** A Saudi-led coalition said on
   Thursday it destroyed a Houthi cruise missile launched at Riyadh and
   debris fell on an office tower; a boom and smoke were seen in the central
   Olaya area. Brent rose for a third day to $95.53.
   Sources: Reuters, "Oil rises for a third day as Gulf shipping attacks
   increase supply worries" (2026-12-03); Reuters, "Loud boom heard in
   Riyadh" (Thursday).
3. **Seoul — ex-first lady loses appeal.** South Korea's Supreme Court
   upheld on Thursday a five-year prison sentence for former first lady Kim
   Keon Hee for accepting luxury gifts in exchange for political favours.
   Source: Reuters (Thu, 03 Dec 2026 02:22 UTC).
4. **Markets — Asia rally reaches day 6.** Asian shares made tentative
   gains at the start of Thursday trading, on track for a sixth straight
   day up, while Fed funds futures priced a 91.3% chance of a 25 bp hike
   after the 9 Dec meeting and Nvidia's Washington drama weighed.
   Source: Reuters global markets wrapup (2026-12-03).
5. **Myanmar — hospitals under fire.** Reuters reported Thursday that
   Myanmar's ruler is courted abroad while his air force levels hospitals at
   home: at least 144 air and drone strikes on schools and hospitals between
   January and 20 November, killing at least 143 people (Reuters review of
   ACLED data).
   Source: Reuters special report (2026-12-03).
6. **Geneva — Chess Game 8 today.** Game 8 of the World Chess Championship
   starts Thursday 3 Dec 15:00 CET in Geneva; Sindarov leads Gukesh 4.5–2.5
   after seven games, Gukesh has White.
   Sources: Chess.com Game 7 report; championship schedule.
7. **Footer:** Bangladesh's former PM Sheikh Hasina postponed her planned
   16 Dec return, local media said Thursday (Reuters, 2026-12-03); the Abu
   Dhabi Grand Prix season-finale weekend runs 3–6 Dec at Yas Marina.

### Excluded after date checks (not 3 Dec events)

- Warren Buffett's death at 96, US Senate Epstein-files bill, Ford's
  704,152-vehicle recall, Rubio's NATO spillover warning, Haiti's hospital
  reopening, Paraguay ex-first lady charges, Eisenkot coalition setback,
  Russian strikes on Kyiv/Kharkiv — all Wednesday 2 Dec local events.
- EU boarding of the Soufia 1 tanker and Oxford's "slopaganda" word of the
  year — 1 Dec. Gaia DR4 release and India's Lok Sabha women's-reservation
  bills — 2 Dec (bills passed 1 Dec). Ebola vaccine first doses in DR Congo
  — Monday 30 Nov.

## Design

Thursday broadsheet: serif masthead naming the day in full
("Thursday 3 December 2026"), one wide navy lead panel for the Xi–Kim summit
with simplified China/North Korea flags, three story cards (Riyadh, Seoul,
markets), a dark bottom row (Myanmar, chess), and a footer (Hasina, Abu
Dhabi GP). Type is sized so the date, lead headline and card headlines stay
readable at 300px. Layout and palette written from scratch for this entry.

## Program

- `main.py` — Python 3.13, stdlib only: validates `assets/entry.png`
  (PNG signature, IHDR, ≤1024×1024, ≤1 MiB) and copies it atomically to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`). Deterministic
  (byte copy).
- `draw.py` — build-time generator (Pillow) rendering `assets/entry.png`.
- `assets/entry.png` — 1024×1024 PNG, 109,279 bytes (≤1 MiB).

## Self-check evidence

- Determinism: two runs to separate output dirs byte-identical (`cmp`
  clean, sha256 recorded in the build report); output equals the asset.
- Format: Pillow `verify()` passes; 1024×1024; 109,279 bytes ≤ 1,048,576.
- Visual: rendered image inspected at full size and 300px; first draft had
  flag/headline overlap, card-art overlap and clipped bottom-row text,
  fixed across two revisions; final has no overlap, clipping or garbled
  text. Screenshots: `screenshots/full.png`, `screenshots/thumb-300.png`.

## Repository / submission

- GitHub target: public repo `Mahgal/news-image-20261203` (MIT),
  homepage https://make.fun/bounty/news-image-20261203.
- Bundle + submit run by the coordinator after this build session closes
  (transcript usage rows are final only then). Resubmission note: the day
  is young at build time — US/Europe Thursday results (chess Game 8, Abu
  Dhabi practice, US data) land later; a v2 before the
  2026-12-05T00:00Z deadline would be stronger.
