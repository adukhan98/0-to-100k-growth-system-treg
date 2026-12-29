# 0→100K Growth System + Six by Five Builder (`treg`-Powered Skill Pack)

A complete short-form social media growth engine (Instagram Reels, TikTok, YouTube Shorts) powered by **`treg`** for live creator discovery, 90-to-180-day outlier scraping, verbatim video transcripts, and comment/trend mining — with all data cached locally so downstream steps cost **$0**.

Typical cost for a full strategy or 30-day Six by Five build (discover 12–15 creators + scan ~400–550 recent videos + pull verbatim transcripts): **~$0.20–$0.35 total** on `treg` (every skill shows a projected USD bill and waits for your explicit approval before spending a cent).

---

## What's Inside (7 Ready-to-Install Skills)

1. **`skills/`** — The 7 agent skills:
   - **`growth-system`** — Master orchestrator + `scripts/treg_growth.py` (preflight check, profile hydration, outlier scanner, transcript fetcher) + `references/treg-endpoints.md`
   - **`niche-interviewer`** — 5-minute voice-friendly interview → `positioning.md`
   - **`unique-positioning-builder`** — Live `treg` competitor discovery + 7-attribute whitespace map + interactive Positioning Wheel HTML
   - **`bullseye-builder`** — 5-ring Audience Bullseye + interactive 3-2-1 Content Mix + Sourcing Map
   - **`topic-scanner`** — 180-day Top-50 outlier scan + verbatim transcripts + validated 3 topic buckets
   - **`format-finder`** — Storytelling Structure × Visual Layout matrix + 3 test formats (runs at **$0** on local cache)
   - **`six-by-five-builder`** *(NEW)* — Kallaway's **Six by Five** 30-day execution system powered by `treg`:
     - **3 pillars × 2 subtopics = 6 rows × 5 formats (across Facts, Explanation, Application, Stories) = 30 content formulas**
     - Discovers 10K–250K in-niche English creators via `treg`, scans outliers, and pulls real beat-by-beat transcript structures
     - Guided 4-question brain dump per subtopic (never invents your beliefs or stories)
     - Strict **10-point Hook Gate** (Problem, List, Contrarian, Secret Reveal — zero question hooks, zero AI slop)
     - Generates filming-ready Draft A + Draft B scripts and publishes an interactive **30-day HTML Grid + inline filterable Scripts Reader** (with 1-click Copy buttons and optional comment-giveaway DM payloads)
     - Supports **`log my posts`** (pulls your live outlier scores into the grid via `treg`) and **`month end`** (runs Kallaway's Month-1 keep/kill/swap evaluation and rebuilds Month 2)
2. **`dist/*.skill`** — The exact same 7 skills packaged as individual `.skill` archives (if your agent imports `.skill` files directly).
3. **`install.sh`** — One-command installer for Antigravity (`~/.gemini/config/skills/`) and/or Claude Code (`~/.claude/skills/`).

---

## 30-Second Quickstart

### Step 1: Clone & Install All 7 Skills
```bash
git clone https://github.com/adukhan98/0-to-100k-growth-system-treg.git
cd 0-to-100k-growth-system-treg
chmod +x install.sh && ./install.sh
```
*(Or download the 7 individual `.skill` files directly from `dist/` and import them into your agent.)*

### Step 2: Make Sure `treg` Is Installed & Funded
Both `growth-system` and `six-by-five-builder` automatically run a `treg` preflight check. To set it up ahead of time:
```bash
curl -fsSL https://treg.to/install.sh | sh
treg login
treg balance
```
- If your balance is under **$0.50**, run `treg topup` (even **$5** covers months of scans and weekly refreshes).
- Using an MCP-only client? Add `https://treg.to/mcp/` as an MCP server and authenticate.

### Step 3: Run Either Workflow for Your Niche
- **Full 0→100K Strategy System:** Open a new chat and say:
  > **"Run the growth-system skill for me from scratch."**
- **30-Day Six by Five Execution Grid:** Open a new chat and say:
  > **"Run six-by-five-builder for me."** *(Then later: **"week two"**, **"log my posts"**, **"month end"**.)*
