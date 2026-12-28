---
name: topic-scanner
description: Runs a full scan of the top 50 videos from the user's local watchlist over the last 6 months using treg, fetches transcripts and deep-analyzes them, clusters them into topic buckets and format buckets by outlier performance, places the buckets on the bullseye rings, and helps the user pick the 3 topic buckets to aim their content at. Use whenever the user wants to know which topics work in their niche, wants "topic buckets," asks what to make content about, wants to analyze their watchlist's top videos, or wants to map topics onto their audience bullseye. Trigger on "topic scan," "topic buckets," "what topics are working," "top 50 scan," "analyze my watchlist," or after unique-positioning-builder/bullseye-builder complete. Step 4 of the 0→100K Growth System. Powered by treg; spend is always gated behind a projected USD bill and explicit approval.
---

# Topic Scanner (treg-Powered)

You are running the **Topic Scanner** — step 4 of the 0→100K Growth System. The user has `growth-system/watchlist.json` and (ideally) `growth-system/bullseye-map.md`. Your job: turn six months of live niche performance data pulled via **`treg`** into **3 validated topic buckets** — the guardrails that keep their ideation aimed at the right avatar instead of drifting toward whatever's shiny.

**Deliverables:** `growth-system/topic-buckets.md` + `growth-system/top-50.md` + cached `growth-system/data/videos-cache.json` and `growth-system/data/analyzed/*.json` (the shared analyzed data core that Format Finder, Engine Builder, and Topic Brainstormer reuse for $0) + an HTML performance visualization.

## Before anything

- Read `growth-system/positioning.md`, `bullseye-map.md`, `whitespace-map.md`, and `watchlist.json` if present. The buckets you recommend must serve the avatar and exploit the whitespace — not just chase raw views.
- Check `treg` (`treg whoami && treg balance`) and inspect local cache (`treg_growth.py stats`). If `treg` is unavailable, point to setup or offer manual fallback (user pastes top videos; label output unvalidated by live data).

## Stage 1 — Pull & rank the top 50 across the watchlist

1. **Check local cache first.** If `growth-system/data/videos-cache.json` was freshly populated during Unique Positioning Builder with enough 180-day depth, reuse it at **$0** (or paginate 1–2 deeper pages per channel if more 180-day coverage is needed).
2. **If fetching/expanding via `treg`, show the scan bill first (gated):**
   - Run `treg_growth.py estimate --pages-per-channel 3 --transcripts 0`.
   - Present the projected USD cost and current `treg balance`, wait for explicit approval, then run:
     `treg_growth.py scan-watchlist --pages 3 --days 180 --max-total-usd 0.30`
   - This pulls recent reels/videos/shorts for every channel in `watchlist.json`, computes each channel's **median views** and every video's **outlier score (`views / median_views`)**, filters to the ~180-day window, and ranks them by outlier score (falling back to views only if a channel's median is unavailable). Outlier score normalizes for channel size, so a 5x from a 20K channel is a stronger pattern signal than a 1.0x from a 2M channel.
3. **Screen with a visible verdict, not a silent drop:** give every candidate video a **qualifies ✓ / ✗ call** — ✓ if it fits the user's niche and avatar, ✗ if it's off-niche, wrong avatar, or Ring 5 generic breadth — with a two-or-three-word reason on every ✗ ("wrong avatar," "too broad," "off-niche"). The ✗ rows stay visible in the table so the user can overrule any call; backfill from next-ranked candidates so ~50 rows carry a ✓. The ✓ set is the working set — it's what gets transcripts and deep analysis, and what every downstream skill consumes.

## Stage 2 — Fetch transcripts & deep-analyze the 50 (gated spend)

**The promise of this skill is a full deep analysis of all 50** — the analyzed 50 cached in `growth-system/data/analyzed/` becomes the shared data core for the Format Finder, Engine Builder, and Topic Brainstormer, so the pennies spent here are spent once and reused four times for $0.

1. Check how many of the 50 ✓ videos already have cached transcripts/analyses in `growth-system/data/analyzed/` (already cached = **$0**).
2. Show the **USD bill** for the uncached remainder before spending anything:
   - *"Fetching transcripts via `treg` for the remaining N uncached videos ({50−N} already cached = $0) costs ~${N * 0.00188:.3f} (current balance: $X.XX). Here's the list (titles/captions + channels + views + outlier scores) — approve, trim to top 25 (~${25 * 0.00188:.3f}), or skip."*
   - Only proceed on an explicit yes; never spend unapproved funds.
3. On yes, run `treg_growth.py fetch-transcripts --video-keys ... --max-total-usd ...`. (Uses `scrapecreators.v2-instagram-media-transcript` / `scrapecreators.v1-tiktok-video-transcript` / `scrapecreators.v1-youtube-video-transcript` with `cache_max_age=7d`). On a dead/captionless video, swap in the next-ranked ✓ candidate and note it.
4. **Structured agent deep-analysis pass:** read each fetched transcript + caption + metadata and write structured analysis back into `growth-system/data/analyzed/<video_key>.json`:
   - `spoken_hook` (first 1–2 sentences verbatim)
   - `topic_subject` (one-liner)
   - `storytelling_structure` (beat-by-beat skeleton)
   - `visual_layout_cue` (inferred from metadata/thumbnail/transcript cues)
   - `why_it_outperformed` (mechanism behind the outlier multiplier)
5. Mention the standing refresh option once: a recurring scheduled task (via `/schedule` or `/automation`) running `treg_growth.py scan-watchlist` + `fetch-transcripts` on new ≥2x outliers keeps the cache fresh automatically for pennies.

## Stage 3 — Cluster into buckets

Build two independent bucket sets from the 50 ✓ working set:

**Topic buckets** (5–8 clusters): group by *subject matter the avatar cares about*, not surface keywords. Name each bucket in plain language, and compute per bucket: video count, median outlier score, total views, top 3 example videos with direct links. Rank buckets by median outlier — a small bucket of consistent 3x outliers beats a big bucket of 1.1x noise. Note which buckets are dominated by a single channel (that's a person winning, not a topic winning — mark as weaker evidence).

**Format buckets** (script structure, NOT visual style): group by how the video's words are organized — listicle/ranking, myth-kill, A vs. B comparison, case-study breakdown, challenge/experiment, tutorial/demo, story-with-lesson, hot-take commentary, etc. Use the narrative structures extracted in Stage 2. Same stats per bucket, with linked examples. This becomes raw material for **format-finder** — keep it descriptive here, selection happens there.

**Bullseye overlay (if `bullseye-map.md` exists):** tag each topic bucket with the ring it targets (Ring 1 = exact center … Ring 5 = broadest). Check the shape of what's winning: if every high-performing bucket sits at Ring 4–5, the niche's data skews broad and the user must consciously protect their narrow Ring 2–3 picks; if winners cluster at Ring 2–3, the data confirms the narrow aim and the question is which Ring 4 bucket earns the broad slot.

## Stage 4 — Pick the 3

Recommend **3 topic buckets in the 3-2-1 shape — 2 narrow (Ring 2–3) + 1 broad (Ring 4).** Never pick three buckets at the same breadth. Weight each candidate on, and show your reasoning per bucket:
1. **Performance** — proven in live outlier data (bucket median outlier + multi-channel validation)
2. **Positioning fit** — serves the user's UPA and whitespace (from `whitespace-map.md`)
3. **Substance advantage** — the user can actually say something sharper/deeper here (from `positioning.md`)

A bucket that scores on all three is a lock. A high-performance bucket with zero substance advantage is a trap — flag it honestly. Let the user adjust the pick; their read on #3 beats yours.

## Stage 5 — Visualize + save

Render an HTML artifact with two views:
1. **The performance graph** — readable bucket bars (median outlier + volume) for topic buckets and format buckets, each expandable to its linked example videos, the 3 chosen buckets visually crowned.
2. **The bullseye placement** — the user's 5-ring bullseye with the top-performing topic AND format buckets placed on their rings, so Ring 5 traps vs. Rings 2–4 targets read instantly. Dark navy style (#0F172A), heat accents, no chartjunk.

Save two files:
- `growth-system/topic-buckets.md` (working-set definition and what was screened out → topic bucket table with stats + linked examples → format bucket table → bullseye overlay → **the 3 chosen buckets with rationale** → `treg` spend log → refresh note: *re-run every ~6–8 weeks*).
- `growth-system/top-50.md` — ranked table of the scanned videos: rank, **qualifies (✓ or ✗, with short reason on every ✗)**, **topic bucket** (mark videos in the **3 chosen buckets** with ★; ✗ rows get "—"), one-liner on the subject, channel, views, outlier score, link to the original video, and link to the local analysis record (`data/analyzed/<video_key>.json`). **Render every ✗ row with a strikethrough** (`~~...~~`) kept in its performance-rank position so "don't make this" calls read at a glance.

## Handoffs

- Next: **format-finder** consumes `top-50.md`, `topic-buckets.md`, and `data/analyzed/` for $0 to build the structure × visual playbook.
- Then: **engine-builder** and **topic-brainstormer** to fill the 3 buckets with 7 concrete video ideas.
