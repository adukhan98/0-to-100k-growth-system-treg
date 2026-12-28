# treg Endpoint Reference for the 0→100K Growth System

All social data, creator discovery, video scraping, and transcription in this system run through **`treg`** (CLI: `treg call ...` or MCP: `catalog_search` / `call` / `balance`).

## Health & Balance Check

```bash
treg whoami && treg balance
```

If not installed:
```bash
curl -fsSL https://treg.to/install.sh | sh && treg login
```
Or add the MCP server `https://treg.to/mcp/` and authenticate.

## Cost-Gating & Budget Safety Rules

1. **Always show the projected USD cost and current `treg balance` before any batch loop or any call > $0.01.** Wait for explicit approval.
2. **Pass a per-call ceiling** on routed calls: `-H 'X-Treg-Route-Max-Cost: 0.05'`.
3. **Check `daily_free`:** routed `treg.*` tools include daily free quota (`:free` suffix when not paused). If paused or exhausted, call without `:free` after user approval.
4. **Cache locally in `growth-system/data/`:**
   - `growth-system/watchlist.json` — approved creators + platform IDs + median views
   - `growth-system/data/videos-cache.json` — normalized 180-day video pool + outlier scores
   - `growth-system/data/analyzed/<video_id>.json` — transcripts, comments, and structured breakdowns
   - Never re-fetch what is already cached unless the user asks for a refresh.

## Core Endpoints (Verified)

### 1. Creator Discovery

| Job | Endpoint ID | Example CLI Call | Est. Price |
|---|---|---|---|
| Instagram keyword user search | `treg.instagram.search.users` | `treg call treg.instagram.search.users -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"q":"ai coding"}'` | ~$0.002–$0.008/call |
| Instagram Reels search (find active creators by viral Reels) | `treg.instagram.search.reels` | `treg call treg.instagram.search.reels -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"q":"claude code"}'` | ~$0.002/call |
| TikTok keyword user search | `treg.tiktok.search.users` | `treg call treg.tiktok.search.users -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"q":"ai engineering"}'` | ~$0.001–$0.015/call |
| TikTok video search | `treg.tiktok.search.videos` | `treg call treg.tiktok.search.videos -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"q":"game theory"}'` | ~$0.001–$0.002/call |
| YouTube video/Shorts search | `treg.youtube.search.videos` | `treg call treg.youtube.search.videos -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"q":"ai agents"}'` | ~$0.001–$0.002/call |
| YouTube channel search | `tikhub.youtube-web-v2-search-channels` | `treg call tikhub.youtube-web-v2-search-channels --query 'keyword=ai engineering'` | $0.001/call |
| Multi-platform filtered creator search (niche + follower band) | `leewou.creators.search` | `treg call leewou.creators.search --method POST --data '{"platform":"instagram","filters":{"content":{"keywords":"ai tools"},"creator":{"followers":{"min":10000,"max":500000}}},"sort":{"by":"keyword_relevance"},"page_size":10}'` | $0.007/creator returned ($0.07 for 10) |
| Lookalike / "more like this" creators | `leewou.creators.lookalike` | `treg call leewou.creators.lookalike --method POST --data '{"platform":"instagram","filters":{"audience":{"similar_to":"handle"}},"page_size":10}'` | $0.007/creator returned (note: `page_size` excludes reference creator, ask for ≥ 2) |

### 2. Channel Profiles & Watchlist Hydration

| Platform | Endpoint ID | Example CLI Call | Est. Price |
|---|---|---|---|
| Instagram | `treg.instagram.user.profile` | `treg call treg.instagram.user.profile -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"username":"handle"}'` | ~$0.001/call |
| TikTok | `treg.tiktok.user.profile` | `treg call treg.tiktok.user.profile -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"username":"handle"}'` | ~$0.001/call |
| YouTube (by handle) | `scrapecreators.youtube.channel.profile` | `treg call scrapecreators.youtube.channel.profile --query 'handle=handle'` | $0.00188/call |
| YouTube (by channel_id) | `treg.youtube.channel.profile` | `treg call treg.youtube.channel.profile -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"channel_id":"UC..."}'` | ~$0.001/call |

### 3. Recent Videos & 180-Day Outlier Scan

| Platform | Endpoint ID | Example CLI Call | Est. Price |
|---|---|---|---|
| Instagram Reels | `treg.instagram.user.reels` | `treg call treg.instagram.user.reels -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"username":"handle","limit":20}'` | ~$0.001–$0.002/page |
| TikTok Videos | `treg.tiktok.user.videos` | `treg call treg.tiktok.user.videos -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"sec_uid":"...","limit":20}'` | ~$0.001/page |
| YouTube Shorts | `scrapecreators.v1-youtube-channel-shorts` | `treg call scrapecreators.v1-youtube-channel-shorts --query 'handle=handle' --query 'sort=newest'` | $0.00188/page |
| YouTube Videos | `treg.youtube.channel.videos` | `treg call treg.youtube.channel.videos -H 'X-Treg-Route-Max-Cost: 0.02' --data '{"channel_id":"UC..."}'` | ~$0.001/page |

**Outlier Score Formula (computed locally):**
- Collect the channel's recent videos (at least 12–30 posts where available) and compute `median_views` across non-zero view counts.
- `outlier_score = round(video.views / channel.median_views, 2)`.
- Normalizes for channel size: a 5.0x from a 20K account is a stronger pattern signal than a 1.0x from a 2M account.

### 4. Deep Video Analysis — Transcripts, Details & Comments

| Job | Endpoint ID | Example CLI Call | Est. Price |
|---|---|---|---|
| Instagram Reel transcript | `scrapecreators.v2-instagram-media-transcript` | `treg call scrapecreators.v2-instagram-media-transcript --query 'url=https://www.instagram.com/reel/...' --query cache_max_age=7d` | $0.00188/video |
| Instagram post metadata | `scrapecreators.v1-instagram-post` | `treg call scrapecreators.v1-instagram-post --query 'url=https://www.instagram.com/reel/...' --query cache_max_age=7d` | $0.00188/video |
| Instagram post comments | `treg.instagram.post.comments` | `treg call treg.instagram.post.comments -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"url":"https://www.instagram.com/reel/..."}'` | ~$0.0007–$0.0019/call |
| TikTok video transcript | `scrapecreators.v1-tiktok-video-transcript` | `treg call scrapecreators.v1-tiktok-video-transcript --query 'url=https://www.tiktok.com/...' --query language=en` | $0.00188/video |
| TikTok video details | `treg.tiktok.video.detail` | `treg call treg.tiktok.video.detail -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"url":"https://www.tiktok.com/..."}'` | ~$0.001–$0.002/call |
| YouTube / Shorts transcript | `scrapecreators.v1-youtube-video-transcript` | `treg call scrapecreators.v1-youtube-video-transcript --query 'url=https://www.youtube.com/shorts/...' --query language=en` | $0.00188/video |
| YouTube captions (fast alt) | `crawl4ai.youtube.video.captions` | `treg catalog get crawl4ai.youtube.video.captions` | $0.00165/success |

### 5. Fresh Cross-Platform Trend & Pain-Point Mining (Optional Weekly Ideation Boost)

| Job | Endpoint ID | Example CLI Call | Est. Price |
|---|---|---|---|
| Live X (Twitter) viral post search | `treg.x.search.posts` (`:free` when daily quota available) | `treg call treg.x.search.posts:free --data '{"q":"\"your niche\" min_faves:200"}'` | Free (200/day), then ~$0.0007/call |
| GitHub Trending repositories (tech/AI niches) | `crawl4ai.github.trending.repositories` | `treg call crawl4ai.github.trending.repositories --method POST --data '{"since":"weekly"}'` | $0.00165/call |
| Instagram comment pain-point mining | `treg.instagram.post.comments` | `treg call treg.instagram.post.comments -H 'X-Treg-Route-Max-Cost: 0.01' --data '{"url":"https://www.instagram.com/reel/..."}'` | ~$0.0007–$0.0019/call |

### 6. Local Aggregates & Scheduled Refresh

- **Aggregates:** Computed directly from `growth-system/data/analyzed/*.json` and `growth-system/top-50.md` at **$0 cost**.
- **Scheduled Refresh:** Instead of a platform automation rule, use a scheduled recurring task (e.g., `/schedule` or `/automation` running `treg_growth.py scan-watchlist` + `fetch-transcripts` on new ≥2x outliers with a strict USD cap).
