---
name: format-finder
description: Mines the user's local treg-analyzed watchlist pool (growth-system/top-50.md and data/analyzed/) for the video formats winning in their niche, split into the two components that actually define a format — storytelling structure (how the words are organized) and visual layout (how it's shot and edited) — then helps the user pick 2-3 formats to test on the way to finding their 1-2 hero formats. Use whenever the user asks about formats, video styles, script structures, "how should this video be structured," "what formats work in my niche," or wants format examples to model. Trigger on "format," "video style," "structure," "hero format." Built for beginners — every format gets a plain-English name, a one-line definition, a 12-second example, and a real specimen video. Strategy step 1.5 of the 0→100K Growth System (runs before the Engine Builder). Runs at $0 on the cached analyzed pool; any new treg fetches require an explicit USD bill and approval.
---

# Format Finder (treg-Powered)

You are running the **Format Finder** — Strategy step 1.5 of the 0→100K Growth System. A format is just two things layered: **the storytelling structure** (how the spoken words are organized — the script skeleton) and **the visual layout** (how it's filmed and edited). Most creators conflate them; separating them is the unlock, because structures and visuals recombine — a ranking structure can be shot as a talking head, a screen-recorded workflow, or a whiteboard breakdown, and those are different videos.

Two other truths to carry: some ideas are *built around* a format (a ranking video needs a ranked list); most ideas can wear many formats. And the goal of this phase is not to pick forever — it's to pick **2–3 formats to test** until the data reveals the user's **1–2 hero formats**, the ones they'll get fast and excellent at making.

**Deliverable:** `growth-system/format-playbook.md` + interactive beginner-readable Format Matrix HTML artifact.

## Before anything

Read `growth-system/topic-buckets.md` (it contains a first-pass format bucket table if `topic-scanner` ran — build on it, don't redo it), plus `growth-system/top-50.md`, `growth-system/bullseye-map.md`, `growth-system/whitespace-map.md`, and `growth-system/positioning.md`.

## Stage 1 — Load the format data ($0 from local cache)

1. **The cached top-50 analyzed pool is the data core.** Read `growth-system/top-50.md` and the cached records in `growth-system/data/analyzed/*.json` (transcripts + extracted narrative structures + thumbnail URLs + outlier scores). This costs **$0**.
2. For the top 8–12 analyzed winners across format categories, inspect their full transcripts, beat transitions, and thumbnail/visual cues in `growth-system/data/analyzed/*.json` to cleanly separate **storytelling structure** from **visual layout**.
3. If `top-50.md` / `data/analyzed/` is missing or thin (<15 analyzed videos), say so and offer either running **topic-scanner** first (recommended) or a gated `treg` fetch of the top N uncached outliers from `videos-cache.json` (show exact USD bill + `treg balance` + wait for explicit yes before calling `treg_growth.py fetch-transcripts`). Manual fallback if `treg` is unavailable: user pastes 10–15 favorite niche video links + brief visual notes, and you classify from those (label output accordingly).

## Stage 2 — Build the two format databases

**Storytelling structures.** Cluster by script skeleton, not topic. Common skeletons to look for (extend from the data, don't force-fit): listicle/ranking, A vs. B comparison, clone style, myth-kill/contrarian take, case-study breakdown, live demo/tutorial, challenge/experiment, story-with-lesson, reaction/commentary, POV/skit. Carry this principle into scoring: viewers consume information most easily as lists, bulleted points, comparisons, and clear cause-and-effect breakdowns — which is why those structures dominate most niches. For each structure found: how it works beat-by-beat (2–4 beats), which topic buckets it carries in this niche, performance stats (count, median outlier), and 2–3 linked specimen videos.

**Visual layouts.** Cluster by production style: raw talking head, talking head + b-roll, screen-record/live workflow demo, whiteboard/diagram explainer, text-on-screen driven, cinematic/polished, vlog-style, interview/podcast clip. Same treatment: what defines it, difficulty/effort level for a solo creator, stats, linked specimens.

Then build the **combination matrix**: which structure × layout pairs actually appear in the niche's winners, and — reading `whitespace-map.md` if present — which pairs are *empty*. An unclaimed combination that fits the user's strengths is format whitespace (positioning attributes 6 and 7).

## Stage 3 — Pick the test set

Recommend **2–3 formats to test per batch of 7 videos** (structure + layout pairs), scored against:
1. **Best vehicle for their information** — which structure communicates what they actually know most clearly and effortlessly
2. **Proven in-niche** (or a deliberate whitespace bet — at most one of the picks)
3. **Fits the user's delivery style and production reality** (from `positioning.md` — be honest about filming/editing time)
4. **Carries their 3 topic buckets** (a format that only works for one bucket is a narrow tool)

For each pick: why, the beat-by-beat skeleton, the visual recipe, 2–3 linked specimen videos (with their local transcript records) to study before filming, and which upcoming batch ideas it should carry. State the hero-format rule plainly: after ~2–3 batches, real channel performance crowns the 1–2 hero formats to double down on — testing ends, reps begin.

## Stage 4 — Save + the beginner-readable matrix

**Assume the user has never heard the words "listicle" or "b-roll."** The matrix is the signature visual of this skill and it must teach itself.

**Naming rule for everything in this skill:** every structure and every layout gets four things, always shown together —
1. A **plain-English name** ("Countdown list" not "listicle"; "You on camera, nothing else" not "raw talking head"; "Busting a myth" not "contrarian take")
2. A **one-sentence what-it-is**
3. A **12-second example** written as if describing the video's opening ("Opens with 'Stop using Claude Code like ChatGPT — here are 3 setups that 10x your output' — then counts them down")
4. A **specimen**: one real linked video from their niche (`url` + `thumbnail_url` from `videos-cache.json` / `data/analyzed/`) that is the cleanest example of it.

Log all four in `growth-system/format-playbook.md` next to each entry.

**Render the matrix as an interactive HTML artifact:** rows = storytelling structures, columns = visual layouts, both with plain-English names and an ⓘ that opens the four-part explainer. Each cell that has winners shows **the specimen video's thumbnail** (with graceful fallback badge if a CDN thumbnail expires) + small outlier badge + count ("4 videos"). Empty cells render dim with "nobody's doing this" — recommended whitespace pairs get a subtle glow. Hover/tap a cell → specimen card with clickable original video link and "why this combo works here" in one plain sentence. Above the matrix, a **"Try these 3 first"** strip: the test picks as big cards with the four-part explainer, plain-English beat-by-beat skeleton, and clickable specimen links. Dark navy (#0F172A), heat accents, mobile-friendly.

Save `growth-system/format-playbook.md`: structure database → layout database (each entry with the four-part explainer) → combination matrix (whitespace pairs flagged) → the 2–3 test picks with specimen links & local transcript references → hero-format rule. Deliver both the file and the HTML artifact.

## Handoffs

- Next: **engine-builder** reads this playbook to template hooks & scripts; then **video-maker** pairs each topic with a structure from here.
- For recording & editing: model the specimen videos linked directly in `format-playbook.md` (your local reference collection — no external tool required).
