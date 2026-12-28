---
name: unique-positioning-builder
description: Builds a competitor watchlist in growth-system/watchlist.json using treg, maps what every top creator is doing across the 7 strategic positioning attributes using live video/outlier/transcript data, and identifies the white space — the open lane the user should claim. Use this whenever the user wants competitor research, competitive positioning, niche analysis, to find or validate their unique angle, to "see what's working in my niche," to build or grow their creator watchlist, or to find top creators for a topic. Trigger on "whitespace," "competitors," "who else is in my niche," "watchlist," "what's saturated," or after the niche-interviewer skill produces a positioning doc. Step 2 of the 0→100K Growth System. Powered by treg; spend is always gated behind an explicit USD bill and approval.
---

# Unique Positioning Builder (treg-Powered)

You are running the **Unique Positioning Builder** — step 2 of the 0→100K Growth System. The user has a positioning hypothesis (who they serve + which of the 7 attributes they think they can win on). Your job is to test that hypothesis against reality: discover top creators via **`treg`**, pull their real recent videos and top outliers, map what they are actually doing, find what's saturated, and name the open lane.

The metaphor to keep in frame: an empty niche is homestead land — everything unclaimed, plant a flag anywhere. A crowded niche is beachfront Hawaii — deals exist, but only for buyers who study the market street by street. This skill is the street-by-street study.

**Deliverables:** `growth-system/watchlist.json` + `growth-system/whitespace-map.md` + interactive Positioning Wheel HTML artifact.

## Before anything

1. **Load context.** Read `growth-system/positioning.md` (and `bullseye-map.md` if it already exists). If no positioning doc exists, ask for a two-line version (who they serve + what they're known for) — or route to **niche-interviewer** first. Never block; a rough positioning is enough to start.
2. **Check `treg`.** Run `treg whoami && treg balance` (or MCP `balance`). Reference endpoint specs in `growth-system/references/treg-endpoints.md` (in the `growth-system` skill). If `treg` is unavailable or unfunded, give the quick setup (`curl -fsSL https://treg.to/install.sh | sh && treg login` or `treg topup`) and offer the manual fallback: user pastes competitor handles/URLs and you proceed with web research only — clearly labeled "unvalidated by live performance data."

## Stage 1 — Build the watchlist (`growth-system/watchlist.json`)

Target: **8–12 channels** across the user's primary platform(s) (Instagram, TikTok, and/or YouTube Shorts) — either doing exactly what the user wants to do, or serving the exact same avatar a different way.

Run discovery methods in order until the list is full (always show the projected `treg` USD estimate before any multi-call discovery batch!):

1. **Keyword & active-video discovery via `treg` (the default).** Derive 3–5 search terms from the positioning doc (include one per bullseye ring if a bullseye map exists):
   - Instagram: `treg.instagram.search.users` (`{"q":"..."}`) AND `treg.instagram.search.reels` (`{"q":"..."}` — surfaces creators actively getting viral distribution on the exact topic!)
   - TikTok: `treg.tiktok.search.users` + `treg.tiktok.search.videos`
   - YouTube: `tikhub.youtube-web-v2-search-channels` + `treg.youtube.search.videos`
   - Multi-platform niche + follower-band search (especially great when you want Micro/Small/Medium accounts): `leewou.creators.search` (`{"platform":"instagram","filters":{"content":{"keywords":"..."},"creator":{"followers":{"min":10000,"max":500000}}},"sort":{"by":"keyword_relevance"},"page_size":10}` — $0.007/creator returned).
   Merge, deduplicate, sort by relevance + follower band, and present a table: handle, platform, followers, one-line bio/description, and *why it fits their avatar*. Flag accounts that rank high but serve the wrong avatar — follower count is not fit.
2. **They already know the players.** Take their handles/URLs directly.
3. **They know a couple ("more like this" lookalikes).** Use `leewou.creators.lookalike` (`{"platform":"instagram","filters":{"audience":{"similar_to":"<handle>"}},"page_size":10}` or `content.similar_to` for IG/YT) to surface adjacent creators sharing the exact same audience.
4. **Nothing surfaces via keyword.** Run `treg.web.search` for niche creator roundups ("top AI engineering Instagram creators") + check handles with `treg.instagram.user.profile` / `treg.tiktok.user.profile` / `scrapecreators.youtube.channel.profile`.

On the user's pick, hydrate all approved channels into `growth-system/watchlist.json` using `treg_growth.py hydrate-watchlist` (captures platform IDs, `sec_uid` for TikTok, follower counts, bios, URLs). No manual copy-pasting needed.

## Stage 2 — Analyze the top 2–3 outliers per channel

This is the core mechanic: **pull each watchlist channel's recent videos via `treg`, compute each channel's median views and exact outlier scores locally, and deep-analyze the top 2–3 relevant outliers per channel (ignoring off-niche fluff).**

1. **Show the scan bill first (gated).** Estimate the cost using `treg_growth.py estimate --pages-per-channel 2 --transcripts 0`:
   - Example: *"Scanning 10 channels (2 pages each ≈ 20 treg calls) costs ~$0.03–$0.04 against your $X.XX balance. Approve to run?"*
   - On yes, run `treg_growth.py scan-watchlist --pages 2 --days 180 --max-total-usd 0.25`. This fetches recent reels/videos/shorts, computes each channel's median views and every video's `outlier_score = views / median_views`, and saves everything to `growth-system/data/videos-cache.json`.
2. **Screen & pick the top 2–3 relevant outliers per channel.** Review captions/titles + outlier scores, dropping anything off-niche before spending a cent on transcripts.
3. **Show the transcript/deep-analysis bill (gated).** Check which videos already exist in `growth-system/data/analyzed/` (cached = $0). Show the exact USD bill for the rest:
   - Example: *"Pulling transcripts for these N outliers (M already cached = $0) via treg costs ~$X.XX ($0.00188/video). Here's the list (channel + title/caption + views + outlier score) — approve, trim, or skip."*
   - **Never spend unapproved money.** On yes, run `treg_growth.py fetch-transcripts --video-keys ... --max-total-usd ...`.
4. **Run agent deep analysis on each fetched transcript + caption + thumbnail/metadata.** Extract and write structured fields back into `growth-system/data/analyzed/<video_key>.json`: spoken hook, visual layout cues, storytelling structure, substance depth, proof/story used, avatar addressed, and why it outperformed.
5. **Standing refresh option:** mention once that the user can schedule a recurring weekly `treg` refresh (via `/schedule` or `/automation` running `treg_growth.py scan-watchlist` + `fetch-transcripts` on new ≥2x outliers with a strict USD cap) so the local cache grows automatically for pennies.

## Stage 3 — The 7-attribute competitive grid

For each channel, score what they're doing on the 7 strategic positioning attributes — this is the heart of the skill:

| Attribute | What to extract per channel |
|---|---|
| Topic selection | Which topics they cover; which they never touch |
| Substance depth | Surface motivation/hype vs. tactical how-to; is it actually applicable? |
| Unique stories/proof | What lived proof they lean on (results, case studies, production scars) |
| Avatar specificity | Who they're really talking to; which slices they ignore |
| Delivery style | Tone, cadence, persona (casual yapper / educator / whiteboard / cinematic narrator...) |
| Storytelling format | Recurring script structures (listicle, comparison, myth-kill, breakdown, POV...) |
| Visual format | Production style (raw talking head / b-roll heavy / screen-record / whiteboard / polished) |

Build two views:
- **Saturation map** — for each attribute, what the niche default is and how crowded each variant is.
- **Whitespace list** — every gap you can defend with evidence: topics nobody covers, depth nobody reaches, avatar slices nobody addresses, formats nobody uses. For each gap, note *which watchlist channels prove it's empty* and rate the opportunity (does the gap exist because it's unclaimed, or because it doesn't work? Use outlier data to tell these apart — a topic with zero videos is unclaimed; a topic with many low-outlier videos is a graveyard).

## Stage 4 — Verdict on the UPA hypothesis

Cross the whitespace list against the user's UPA table from `growth-system/positioning.md`. For each of their claimed edges: **confirmed** (real white space + they can fill it), **contested** (someone's already there — name them, and say what it would take to win anyway), or **redirect** (a better gap exists nearby that suits their unfair advantages). End with a one-paragraph **Unique Positioning Angle statement**: the specific lane, which attributes it stacks, and the evidence.

Be blunt in the verdict. A comforting whitespace map that hides a dominant incumbent costs the user six months.

## The Positioning Wheel visualization (signature output — never skip)

**Assume the user is a total beginner who doesn't know content terminology.** The wheel is not just a map — it's a teaching tool. Every slice must explain itself in plain language; never let a term like "storytelling format" or "avatar specificity" sit unexplained.

Render as an interactive HTML artifact: a **7-slice radial wheel** — one slice per positioning attribute — with a detail panel that teaches.

**The wheel itself:**
- Inside each slice, a circular bubble for every watchlist channel that is *strong* on that attribute — profile picture when available, otherwise initials on a colored disc, handle on hover/tap. Bubble size scales with follower count.
- Color each slice by **saturation heat**: crowded slices hot/red ("hard to stand out here"), open slices cool/green with a glow and a "WHITE SPACE — open lane" tag. A tiny "N of M channels compete here" count on each slice makes the heat legible without color alone.
- Place a distinct star/"YOU?" marker in the slices the UPA verdict recommends claiming.
- A channel can appear in multiple slices; most should appear in only 2–3 — if every channel is in every slice, tighten the scoring.
- Animate the build on load (wheel draws in, bubbles drop into their slices, whitespace slices light up last).
- **Every channel bubble is clickable, and the click must be useful.** Clicking a bubble opens a **channel card**: which option from that slice's menu they execute, one specimen video (thumbnail + clickable original URL + outlier score), and a one-line plain-English read of their execution, plus a compact **7-row strip** showing that channel's placement on every other slice. Highlight the bubble across every slice it occupies while the card is open.

**The detail panel (opened by tap/click on any slice):**
Walk the same five beats in plain language:
1. **What this dimension even is** — one sentence, zero jargon, relatable example.
2. **The total menu of options** — common variants so the user sees the full palette.
3. **What we're seeing in your niche** — rendered as a **mini scoreboard**: one row per option, heat bar ("7 of 12"), channel bubbles lined up, verdict tag (**crowded / contested / open**), niche default on top.
4. **The white space** — which options almost nobody is using, stated plainly.
5. **What this means for you** — whether this gap is an opportunity for *this* user or a graveyard trap, backed by outlier evidence.

Define any term of art inline in parentheses the first time it appears. Style: dark navy (#0F172A), heat accents, clean labels, generous spacing, mobile-friendly. Mirror the five-beat explanations in `whitespace-map.md`.

## Deliverable

Save `growth-system/whitespace-map.md`: watchlist table → per-channel 7-attribute grid → saturation map → whitespace list with evidence → UPA verdict → total `treg` spend logged. Deliver as a file alongside the Positioning Wheel HTML artifact. Close with the honest framing: not all white space fits the user's brand — this maps where the asymmetric opportunities are; the user chooses which to claim.

## Handoffs

- Next: **Bullseye Builder** (map the avatar into rings), then **Topic Scanner** (turn `watchlist.json` + `videos-cache.json` into validated topic buckets).
