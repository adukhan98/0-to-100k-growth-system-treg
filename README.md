# 0→100K Growth System (`treg`-Powered Skill Pack)

A complete short-form social media growth engine (Instagram Reels, TikTok, YouTube Shorts) powered by **`treg`** for live creator discovery, 180-day outlier scraping, verbatim video transcripts, and comment/trend mining — with all data cached locally so downstream steps cost **$0**.

Typical cost for a full strategy run (discover 12 creators + scan ~400 recent videos + pull 45–50 verbatim transcripts): **~$0.20–$0.35 total** on `treg` (and every skill shows a projected USD bill and waits for your explicit approval before spending a cent).

---

## What's Inside

1. **`skills/`** — The 6 ready-to-install agent skills:
   - `growth-system` — Master orchestrator + `scripts/treg_growth.py` (preflight check, profile hydration, 180-day outlier scanner, transcript fetcher) + `references/treg-endpoints.md`
   - `niche-interviewer` — 5-minute voice-friendly interview → `positioning.md`
   - `unique-positioning-builder` — Live `treg` competitor discovery + 7-attribute whitespace map + interactive Positioning Wheel HTML
   - `bullseye-builder` — 5-ring Audience Bullseye + interactive 3-2-1 Content Mix + Sourcing Map
   - `topic-scanner` — 180-day Top-50 outlier scan + verbatim transcripts + validated 3 topic buckets
   - `format-finder` — Storytelling Structure × Visual Layout matrix + 3 test formats (runs at **$0** on local cache)
2. **`dist/*.skill`** — The exact same 6 skills packaged as individual `.skill` archives (if your agent imports `.skill` files directly).
3. **`install.sh`** — One-command installer for Antigravity (`~/.gemini/config/skills/`) and/or Claude Code (`~/.claude/skills/`).

---

## 30-Second Quickstart

### Step 1: Clone & Install the Skills
```bash
git clone https://github.com/adukhan98/0-to-100k-growth-system-treg.git
cd 0-to-100k-growth-system-treg
chmod +x install.sh && ./install.sh
```
*(Or download the 6 individual `.skill` files directly from `dist/` and import them into your agent.)*

### Step 2: Make Sure `treg` Is Installed & Funded
When you start, the `growth-system` skill automatically runs a `treg` preflight check. If you want to set it up ahead of time:
```bash
curl -fsSL https://treg.to/install.sh | sh
treg login
treg balance
```
- If your balance is under **$0.50**, run `treg topup` (even **$5** covers months of scans and weekly refreshes).
- Using an MCP-only client? Add `https://treg.to/mcp/` as an MCP server and authenticate.

### Step 3: Run the Growth System for Your Niche
Open a new chat in your AI agent and say:
> **"Run the growth-system skill for me from scratch."**

The agent will:
1. Check `treg` install, login, and balance automatically (prompting you if install or top-up is needed).
2. Run a crisp 5-minute interview to lock your positioning & ideal viewer.
3. Discover 8–12 real creators in your niche via `treg`, scan their 180-day outliers, pull verbatim transcripts, and map your open white space.
4. Build your 5-ring Bullseye, 3-2-1 Content Mix, Top-50 outlier table, Format Playbook, and first filming-ready batch!
