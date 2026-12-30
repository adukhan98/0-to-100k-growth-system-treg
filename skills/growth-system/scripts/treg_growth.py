#!/usr/bin/env python3
"""
treg_growth.py — Deterministic treg data layer for the 0->100K Growth System.

Manages local structured state + live treg CLI calls:
  - growth-system/watchlist.json          (approved channels + platform IDs + medians)
  - growth-system/data/videos-cache.json  (normalized ~180-day video pool + outlier scores)
  - growth-system/data/analyzed/<id>.json (transcripts + deep analysis cache)

All commands print real USD spend from treg's `_treg.charged_micro`.
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


DEFAULT_STATE_DIR = Path("growth-system")


def run_treg_json(args: List[str], max_cost: Optional[str] = None) -> Tuple[Optional[Dict[str, Any]], int, str]:
    """Run `treg --json call ...` and return (parsed_json, charged_micro, error_msg)."""
    cmd = ["treg", "--json", "call"] + args
    if max_cost is not None:
        cmd.extend(["-H", f"X-Treg-Route-Max-Cost: {max_cost}"])
    proc = subprocess.run(cmd, capture_output=True, text=True)
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()
    if proc.returncode != 0:
        return None, 0, stderr or stdout or f"treg exited {proc.returncode}"
    # treg --json prints one JSON object per line; try whole stdout first so
    # Unicode line separators (\u2028/\u2029) inside captions never split JSON.
    parsed = None
    try:
        parsed = json.loads(stdout)
    except json.JSONDecodeError:
        for line in reversed(stdout.split("\n")):
            line = line.strip()
            if not line:
                continue
            try:
                parsed = json.loads(line)
                break
            except json.JSONDecodeError:
                continue
    if parsed is None:
        return None, 0, f"Could not parse JSON from treg output: {stdout[:300]}"
    treg_meta = parsed.get("_treg", {}) if isinstance(parsed, dict) else {}
    charged = int(treg_meta.get("charged_micro") or 0)
    return parsed, charged, ""


def ensure_dirs(state_dir: Path) -> Tuple[Path, Path, Path]:
    data_dir = state_dir / "data"
    analyzed_dir = data_dir / "analyzed"
    analyzed_dir.mkdir(parents=True, exist_ok=True)
    return state_dir / "watchlist.json", data_dir / "videos-cache.json", analyzed_dir


def load_json(path: Path, default: Any) -> Any:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def save_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def safe_int(val: Any) -> int:
    if val is None:
        return 0
    if isinstance(val, bool):
        return 0
    if isinstance(val, (int, float)):
        return int(val)
    s = str(val).strip().replace(",", "")
    m = re.match(r"^([\d.]+)\s*([KkMmBb])?$", s)
    if m:
        num = float(m.group(1))
        suf = (m.group(2) or "").upper()
        mult = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}.get(suf, 1)
        return int(num * mult)
    digits = re.sub(r"[^\d]", "", s)
    return int(digits) if digits else 0


def parse_timestamp(val: Any) -> Optional[str]:
    if val is None:
        return None
    if isinstance(val, (int, float)):
        ts = float(val)
        if ts > 1e12:
            ts /= 1000.0
        if ts > 1e8:
            return dt.datetime.fromtimestamp(ts, tz=dt.timezone.utc).isoformat()
        return None
    s = str(val).strip()
    if not s:
        return None
    if s.isdigit():
        return parse_timestamp(int(s))
    # ISO-8601 attempt
    try:
        cleaned = s.replace("Z", "+00:00")
        return dt.datetime.fromisoformat(cleaned).astimezone(dt.timezone.utc).isoformat()
    except ValueError:
        pass
    # Relative dates like "2 weeks ago", "3 months ago", "5 days ago"
    m = re.search(r"(\d+)\s+(second|minute|hour|day|week|month|year)s?\s+ago", s.lower())
    if m:
        qty = int(m.group(1))
        unit = m.group(2)
        days = {"second": 0, "minute": 0, "hour": 0, "day": 1, "week": 7, "month": 30, "year": 365}[unit] * qty
        return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
    return None


def make_video_key(platform: str, raw_id: str, url: str) -> str:
    base = raw_id or hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", f"{platform}_{base}")
    return safe[:80]


def normalize_instagram_reel(item: Dict[str, Any], handle: str) -> Optional[Dict[str, Any]]:
    # Handle varied provider nesting (crawl4ai, scrapecreators, tikhub, anyapi)
    media = item.get("media") if isinstance(item.get("media"), dict) else item
    if not isinstance(media, dict):
        return None
    shortcode = (
        media.get("code")
        or media.get("shortcode")
        or media.get("short_code")
        or ""
    )
    raw_id = str(media.get("id") or media.get("pk") or shortcode or "")
    url = media.get("url") or media.get("permalink") or (f"https://www.instagram.com/reel/{shortcode}/" if shortcode else "")
    if not url and not raw_id:
        return None
    views = (
        safe_int(media.get("play_count"))
        or safe_int(media.get("ig_play_count"))
        or safe_int(media.get("video_view_count"))
        or safe_int(media.get("view_count"))
        or safe_int(media.get("views"))
    )
    likes = safe_int(media.get("like_count") or media.get("likes") or (media.get("edge_liked_by") or {}).get("count"))
    comments = safe_int(media.get("comment_count") or media.get("comments") or (media.get("edge_media_to_comment") or {}).get("count"))
    caption_obj = media.get("caption")
    if isinstance(caption_obj, dict):
        caption = caption_obj.get("text") or ""
    elif isinstance(caption_obj, str):
        caption = caption_obj
    else:
        caption = media.get("caption_text") or media.get("title") or ""
    thumb = (
        media.get("thumbnail_url")
        or media.get("display_url")
        or media.get("cover_url")
        or ((media.get("image_versions2") or {}).get("candidates") or [{}])[0].get("url")
        or ""
    )
    published = parse_timestamp(
        media.get("taken_at")
        or media.get("taken_at_timestamp")
        or media.get("timestamp")
        or media.get("created_at")
    )
    duration = media.get("video_duration") or media.get("duration") or None
    return {
        "video_key": make_video_key("instagram", shortcode or raw_id, url),
        "platform": "instagram",
        "handle": handle,
        "raw_id": raw_id,
        "shortcode": shortcode,
        "url": url,
        "title_or_caption": caption.strip(),
        "views": views,
        "likes": likes,
        "comments": comments,
        "published_at": published,
        "duration_sec": duration,
        "thumbnail_url": thumb,
    }


def normalize_tiktok_video(item: Dict[str, Any], handle: str) -> Optional[Dict[str, Any]]:
    if not isinstance(item, dict):
        return None
    aweme_id = str(item.get("aweme_id") or item.get("post_id") or item.get("id") or item.get("video_id") or "")
    url = item.get("url") or item.get("share_url") or (f"https://www.tiktok.com/@{handle}/video/{aweme_id}" if aweme_id else "")
    if not url and not aweme_id:
        return None
    stats = item.get("statistics") or item.get("stats") or {}
    views = safe_int(stats.get("play_count") or stats.get("playCount") or stats.get("plays") or item.get("play_count") or item.get("views"))
    likes = safe_int(stats.get("digg_count") or stats.get("diggCount") or stats.get("likes") or item.get("likes"))
    comments = safe_int(stats.get("comment_count") or stats.get("commentCount") or stats.get("comments") or item.get("comments"))
    caption = item.get("desc") or item.get("description") or item.get("title") or item.get("caption") or ""
    video_obj = item.get("video") if isinstance(item.get("video"), dict) else {}
    cover = video_obj.get("cover") or video_obj.get("origin_cover") or item.get("cover") or {}
    if isinstance(cover, dict):
        thumb = (cover.get("url_list") or [""])[0]
    elif isinstance(cover, str):
        thumb = cover
    else:
        thumb = item.get("thumbnail_url") or ""
    published = parse_timestamp(item.get("create_time") or item.get("createTime") or item.get("created_at") or item.get("published_at"))
    duration = video_obj.get("duration") or item.get("duration") or item.get("duration_s")
    if isinstance(duration, (int, float)) and duration > 1000:
        duration = round(duration / 1000.0, 1)
    return {
        "video_key": make_video_key("tiktok", aweme_id, url),
        "platform": "tiktok",
        "handle": handle,
        "raw_id": aweme_id,
        "shortcode": aweme_id,
        "url": url,
        "title_or_caption": str(caption).strip(),
        "views": views,
        "likes": likes,
        "comments": comments,
        "published_at": published,
        "duration_sec": duration,
        "thumbnail_url": thumb,
    }


def normalize_youtube_video(item: Dict[str, Any], handle: str) -> Optional[Dict[str, Any]]:
    if not isinstance(item, dict):
        return None
    vid = str(item.get("id") or item.get("videoId") or item.get("video_id") or "")
    url = item.get("url") or (f"https://www.youtube.com/shorts/{vid}" if vid else "")
    if not url and not vid:
        return None
    views = safe_int(item.get("viewCountInt") or item.get("views") or item.get("viewCount") or item.get("view_count"))
    likes = safe_int(item.get("likes") or item.get("likeCount") or item.get("like_count"))
    comments = safe_int(item.get("comments") or item.get("commentCount") or item.get("comment_count"))
    title = item.get("title") or item.get("description") or ""
    thumb = item.get("thumbnail") or item.get("thumbnail_url") or ""
    if isinstance(thumb, list) and thumb:
        thumb = thumb[-1].get("url", "") if isinstance(thumb[-1], dict) else str(thumb[-1])
    elif isinstance(thumb, dict):
        thumb = thumb.get("url", "")
    published = parse_timestamp(item.get("publishedTime") or item.get("publishedTimeText") or item.get("published_at") or item.get("date"))
    return {
        "video_key": make_video_key("youtube", vid, url),
        "platform": "youtube",
        "handle": handle,
        "raw_id": vid,
        "shortcode": vid,
        "url": url,
        "title_or_caption": str(title).strip(),
        "views": views,
        "likes": likes,
        "comments": comments,
        "published_at": published,
        "duration_sec": item.get("lengthSeconds") or item.get("duration"),
        "thumbnail_url": str(thumb),
    }


def cmd_check(_args: argparse.Namespace) -> int:
    for sub in (["treg", "whoami"], ["treg", "balance"]):
        p = subprocess.run(sub, text=True)
        if p.returncode != 0:
            return p.returncode
    return 0


def cmd_preflight(args: argparse.Namespace) -> int:
    """Verify treg CLI installed, authenticated, and funded above min_usd."""
    if not shutil.which("treg"):
        print("STATUS: INSTALL_NEEDED")
        print("treg CLI is not installed on this machine.")
        print("NEXT: Run `curl -fsSL https://treg.to/install.sh | sh && treg login` (or connect MCP https://treg.to/mcp/).")
        return 2

    who = subprocess.run(["treg", "whoami"], capture_output=True, text=True)
    if who.returncode != 0 or "not signed in" in (who.stdout + who.stderr).lower():
        print("STATUS: LOGIN_NEEDED")
        print("treg is installed, but you are not signed in yet.")
        print("NEXT: Run `treg login` (or `treg login --email you@domain.com`), then re-run preflight.")
        return 3

    bal = subprocess.run(["treg", "balance"], capture_output=True, text=True)
    combined = bal.stdout + "\n" + bal.stderr
    m = re.search(r"Balance\s+\$([0-9]+(?:\.[0-9]+)?)", combined)
    usd = float(m.group(1)) if m else 0.0
    print(who.stdout.strip())
    print(f"Detected treg balance: ${usd:.2f} (recommended minimum: ${args.min_usd:.2f})")
    if usd < args.min_usd:
        print("STATUS: TOPUP_NEEDED")
        print(f"Your treg balance (${usd:.2f}) is below the ${args.min_usd:.2f} recommended minimum for a full niche scan (~$0.20-$0.35).")
        print("NEXT: Run `treg topup` to add funds (even $5 covers months of scans), then continue.")
        return 4

    print("STATUS: READY")
    return 0


def cmd_estimate(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir)
    wl_path, _, analyzed_dir = ensure_dirs(state_dir)
    wl = load_json(wl_path, {"channels": []})
    n_channels = args.channels if args.channels is not None else len(wl.get("channels", []))
    pages = args.pages_per_channel
    n_transcripts = args.transcripts
    already = len(list(analyzed_dir.glob("*.json"))) if analyzed_dir.exists() else 0

    profile_cost = n_channels * 0.0015
    scan_cost = n_channels * pages * 0.0018
    transcript_cost = max(0, n_transcripts) * 0.00188
    total = profile_cost + scan_cost + transcript_cost

    print(f"Estimated treg cost:")
    print(f"  Profiles ({n_channels} channels):            ~${profile_cost:.4f}")
    print(f"  Video scan ({n_channels} ch x {pages} pages):   ~${scan_cost:.4f}")
    print(f"  Transcripts ({n_transcripts} videos):          ~${transcript_cost:.4f}  (already cached locally: {already})")
    print(f"  Projected total:                     ~${total:.4f}")
    return 0


def cmd_hydrate_watchlist(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir)
    wl_path, _, _ = ensure_dirs(state_dir)
    wl = load_json(wl_path, {"updated_at": None, "channels": []})
    existing = {(c["platform"], c["handle"].lower()): c for c in wl.get("channels", [])}
    total_micro = 0

    for spec in args.channel:
        if ":" not in spec:
            print(f"Skipping invalid spec '{spec}' (expected platform:handle)", file=sys.stderr)
            continue
        platform, handle = spec.split(":", 1)
        platform = platform.strip().lower()
        handle = handle.strip().lstrip("@")
        record: Dict[str, Any] = existing.get((platform, handle.lower()), {
            "platform": platform,
            "handle": handle,
            "bullseye_ring": args.ring,
            "why_fit": args.why_fit or "",
        })
        if args.ring is not None:
            record["bullseye_ring"] = args.ring
        if args.why_fit:
            record["why_fit"] = args.why_fit

        if platform == "instagram":
            data, micro, err = run_treg_json(["treg.instagram.user.profile", "--data", json.dumps({"username": handle})], max_cost="0.01")
            total_micro += micro
            if err or not data:
                print(f"[WARN] instagram:@{handle}: {err}", file=sys.stderr)
            else:
                out = (data.get("result") or {}).get("output") or {}
                record.update({
                    "platform_id": str(out.get("user_id") or record.get("platform_id") or ""),
                    "display_name": out.get("full_name") or handle,
                    "followers": safe_int(out.get("followers")),
                    "bio": out.get("biography") or "",
                    "url": f"https://www.instagram.com/{handle}/",
                })
        elif platform == "tiktok":
            data, micro, err = run_treg_json(["treg.tiktok.user.profile", "--data", json.dumps({"username": handle})], max_cost="0.01")
            total_micro += micro
            if err or not data:
                print(f"[WARN] tiktok:@{handle}: {err}", file=sys.stderr)
            else:
                out = (data.get("result") or {}).get("output") or {}
                record.update({
                    "platform_id": str(out.get("sec_uid") or out.get("user_id") or record.get("platform_id") or ""),
                    "display_name": out.get("nickname") or handle,
                    "followers": safe_int(out.get("followers")),
                    "bio": out.get("biography") or "",
                    "url": f"https://www.tiktok.com/@{handle}",
                })
        elif platform == "youtube":
            data, micro, err = run_treg_json(["scrapecreators.youtube.channel.profile", "--query", f"handle={handle}"])
            total_micro += micro
            if err or not data:
                print(f"[WARN] youtube:@{handle}: {err}", file=sys.stderr)
            else:
                res = data.get("result") or {}
                record.update({
                    "platform_id": str(res.get("channelId") or res.get("id") or record.get("platform_id") or ""),
                    "display_name": res.get("name") or res.get("title") or handle,
                    "followers": safe_int(res.get("subscriberCount") or res.get("subscribers")),
                    "bio": res.get("description") or "",
                    "url": f"https://www.youtube.com/@{handle}",
                })
        else:
            print(f"[WARN] Unsupported platform: {platform}", file=sys.stderr)
            continue

        record["hydrated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        existing[(platform, handle.lower())] = record
        print(f"Hydrated {platform}:@{handle} ({record.get('followers', 0):,} followers)")

    wl["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    wl["channels"] = list(existing.values())
    save_json(wl_path, wl)
    print(f"Saved {len(wl['channels'])} channels to {wl_path} | Spent: ${total_micro / 1_000_000:.5f}")
    return 0


def cmd_scan_watchlist(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir)
    wl_path, cache_path, analyzed_dir = ensure_dirs(state_dir)
    wl = load_json(wl_path, {"channels": []})
    channels = wl.get("channels", [])
    if not channels:
        print(f"No channels in {wl_path}. Run hydrate-watchlist first.", file=sys.stderr)
        return 1

    cache = load_json(cache_path, {"updated_at": None, "videos": []})
    videos_by_key: Dict[str, Dict[str, Any]] = {v["video_key"]: v for v in cache.get("videos", [])}
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=args.days)
    total_micro = 0
    budget_micro = int(args.max_total_usd * 1_000_000)

    for ch in channels:
        if total_micro >= budget_micro:
            print(f"Reached max budget ${args.max_total_usd:.4f}; stopping scan cleanly.")
            break
        platform = ch["platform"]
        handle = ch["handle"]
        collected: List[Dict[str, Any]] = []
        cursor: Optional[str] = None

        for page in range(args.pages):
            if total_micro >= budget_micro:
                break
            if platform == "instagram":
                body: Dict[str, Any] = {"username": handle, "limit": 20}
                if cursor:
                    body["cursor"] = cursor
                data, micro, err = run_treg_json(["treg.instagram.user.reels", "--data", json.dumps(body)], max_cost="0.02")
                total_micro += micro
                if err or not data:
                    print(f"[WARN] IG reels @{handle} p{page+1}: {err}", file=sys.stderr)
                    break
                out = (data.get("result") or {}).get("output") or {}
                rows = out.get("reels") or []
                for r in rows:
                    norm = normalize_instagram_reel(r, handle)
                    if norm:
                        collected.append(norm)
                cursor = out.get("next_cursor")
                if not cursor or out.get("has_more") is False:
                    break
            elif platform == "tiktok":
                sec_uid = ch.get("platform_id")
                if not sec_uid:
                    print(f"[WARN] TikTok @{handle} missing sec_uid; hydrate first.", file=sys.stderr)
                    break
                body = {"sec_uid": sec_uid, "limit": 20}
                if cursor:
                    body["cursor"] = cursor
                data, micro, err = run_treg_json(["treg.tiktok.user.videos", "--data", json.dumps(body)], max_cost="0.02")
                total_micro += micro
                if err or not data:
                    print(f"[WARN] TikTok videos @{handle} p{page+1}: {err}", file=sys.stderr)
                    break
                out = (data.get("result") or {}).get("output") or {}
                rows = out.get("videos") or []
                for r in rows:
                    norm = normalize_tiktok_video(r, handle)
                    if norm:
                        collected.append(norm)
                cursor = out.get("next_cursor")
                if not cursor or out.get("has_more") is False:
                    break
            elif platform == "youtube":
                q = ["--query", f"handle={handle}", "--query", "sort=newest"]
                if cursor:
                    q.extend(["--query", f"continuationToken={cursor}"])
                data, micro, err = run_treg_json(["scrapecreators.v1-youtube-channel-shorts"] + q)
                total_micro += micro
                if err or not data:
                    print(f"[WARN] YT shorts @{handle} p{page+1}: {err}", file=sys.stderr)
                    break
                res = data.get("result") or {}
                rows = res.get("shorts") or res.get("videos") or []
                for r in rows:
                    norm = normalize_youtube_video(r, handle)
                    if norm:
                        collected.append(norm)
                cursor = res.get("continuationToken")
                if not cursor:
                    break
            time.sleep(0.3)

        nonzero_views = [v["views"] for v in collected if v["views"] > 0]
        median_views = int(statistics.median(nonzero_views)) if nonzero_views else 0
        ch["median_views"] = median_views
        ch["last_scraped_at"] = dt.datetime.now(dt.timezone.utc).isoformat()

        kept = 0
        for v in collected:
            pub = v.get("published_at")
            if pub:
                try:
                    if dt.datetime.fromisoformat(pub) < cutoff:
                        continue
                except ValueError:
                    pass
            v["channel_median_views"] = median_views
            v["outlier_score"] = round(v["views"] / median_views, 2) if median_views > 0 else 0.0
            v["analyzed"] = (analyzed_dir / f"{v['video_key']}.json").exists()
            videos_by_key[v["video_key"]] = v
            kept += 1

        print(f"Scanned {platform}:@{handle} -> {len(collected)} fetched, {kept} within {args.days}d | median={median_views:,}")

    all_videos = sorted(videos_by_key.values(), key=lambda x: (x.get("outlier_score", 0), x.get("views", 0)), reverse=True)
    save_json(wl_path, wl)
    save_json(cache_path, {
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "lookback_days": args.days,
        "videos": all_videos,
    })
    print(f"Cached {len(all_videos)} videos in {cache_path} | Total spent: ${total_micro / 1_000_000:.5f}")
    return 0


def cmd_fetch_transcripts(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir)
    _, cache_path, analyzed_dir = ensure_dirs(state_dir)
    cache = load_json(cache_path, {"videos": []})
    videos = cache.get("videos", [])
    by_key = {v["video_key"]: v for v in videos}

    targets: List[Dict[str, Any]] = []
    if args.video_keys:
        for k in args.video_keys:
            if k in by_key:
                targets.append(by_key[k])
    else:
        targets = videos[: args.top]

    total_micro = 0
    budget_micro = int(args.max_total_usd * 1_000_000)
    fetched = 0
    skipped = 0

    for v in targets:
        key = v["video_key"]
        out_path = analyzed_dir / f"{key}.json"
        if out_path.exists() and not args.force:
            skipped += 1
            continue
        if total_micro >= budget_micro:
            print(f"Reached max budget ${args.max_total_usd:.4f}; stopping.")
            break
        platform = v["platform"]
        url = v["url"]
        if platform == "instagram":
            data, micro, err = run_treg_json([
                "scrapecreators.v2-instagram-media-transcript",
                "--query", f"url={url}",
                "--query", "cache_max_age=7d",
            ])
        elif platform == "tiktok":
            data, micro, err = run_treg_json([
                "scrapecreators.v1-tiktok-video-transcript",
                "--query", f"url={url}",
                "--query", "language=en",
            ])
        elif platform == "youtube":
            data, micro, err = run_treg_json([
                "scrapecreators.v1-youtube-video-transcript",
                "--query", f"url={url}",
                "--query", "language=en",
                "--query", "cache_max_age=7d",
            ])
        else:
            continue

        total_micro += micro
        if err or not data:
            print(f"[WARN] transcript {key}: {err}", file=sys.stderr)
            continue
        res = data.get("result") or {}
        transcript_text = ""
        if isinstance(res, dict):
            if isinstance(res.get("transcripts"), list) and res["transcripts"]:
                parts = [t.get("text", "") if isinstance(t, dict) else str(t) for t in res["transcripts"]]
                transcript_text = " ".join(p.strip() for p in parts if p).strip()
            elif isinstance(res.get("transcript"), str):
                transcript_text = res["transcript"].strip()
            elif isinstance(res.get("transcript_only_text"), str):
                transcript_text = res["transcript_only_text"].strip()
            elif isinstance(res.get("text"), str):
                transcript_text = res["text"].strip()

        record = {
            **v,
            "analyzed": True,
            "fetched_transcript_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            "transcript": transcript_text,
            "raw_transcript_response": res,
            "analysis": None,  # Populated by agent during Topic Scanner / Format Finder
        }
        save_json(out_path, record)
        v["analyzed"] = True
        fetched += 1
        print(f"[{fetched}] Transcript saved for {key} ({len(transcript_text)} chars)")
        time.sleep(0.25)

    save_json(cache_path, cache)
    print(f"Done: {fetched} fetched, {skipped} already cached | Total spent: ${total_micro / 1_000_000:.5f}")
    return 0


def cmd_stats(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir)
    wl_path, cache_path, analyzed_dir = ensure_dirs(state_dir)
    wl = load_json(wl_path, {"channels": []})
    cache = load_json(cache_path, {"videos": []})
    analyzed_count = len(list(analyzed_dir.glob("*.json"))) if analyzed_dir.exists() else 0
    print(f"Watchlist channels: {len(wl.get('channels', []))}")
    print(f"Cached videos:      {len(cache.get('videos', []))}")
    print(f"Analyzed records:   {analyzed_count}")
    for i, v in enumerate(cache.get("videos", [])[: args.top], 1):
        flag = "A" if (analyzed_dir / f"{v['video_key']}.json").exists() else "-"
        cap = (v.get("title_or_caption") or "").replace("\n", " ")[:60]
        print(f"{i:2d}. [{flag}] {v.get('outlier_score', 0):5.2f}x | {v.get('views', 0):9,d} views | @{v['handle']} ({v['platform']}) | {cap}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="treg data layer for the 0->100K Growth System")
    parser.add_argument("--state-dir", default=str(DEFAULT_STATE_DIR), help="Path to growth-system/ folder")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check", help="Check treg authentication and USD balance")

    p_pre = sub.add_parser("preflight", help="Verify treg is installed, signed in, and funded before running")
    p_pre.add_argument("--min-usd", type=float, default=0.50, help="Minimum recommended USD balance (default 0.50)")

    p_est = sub.add_parser("estimate", help="Estimate USD spend before running treg calls")
    p_est.add_argument("--channels", type=int, default=None)
    p_est.add_argument("--pages-per-channel", type=int, default=2)
    p_est.add_argument("--transcripts", type=int, default=50)

    p_hyd = sub.add_parser("hydrate-watchlist", help="Fetch channel profiles via treg and update watchlist.json")
    p_hyd.add_argument("channel", nargs="+", help="One or more platform:handle specs (e.g. instagram:handle tiktok:handle youtube:handle)")
    p_hyd.add_argument("--ring", type=int, default=None)
    p_hyd.add_argument("--why-fit", default="")

    p_scan = sub.add_parser("scan-watchlist", help="Pull recent videos for all watchlist channels and compute outlier scores")
    p_scan.add_argument("--pages", type=int, default=2, help="Pages per channel (default 2)")
    p_scan.add_argument("--days", type=int, default=180, help="Lookback window in days (default 180)")
    p_scan.add_argument("--max-total-usd", type=float, default=0.50, help="Hard USD cap for the scan")

    p_tr = sub.add_parser("fetch-transcripts", help="Fetch transcripts via treg for top or selected videos")
    p_tr.add_argument("--top", type=int, default=50)
    p_tr.add_argument("--video-keys", nargs="*", default=None)
    p_tr.add_argument("--max-total-usd", type=float, default=0.25)
    p_tr.add_argument("--force", action="store_true")

    p_st = sub.add_parser("stats", help="Show local cache stats and top cached outliers ($0)")
    p_st.add_argument("--top", type=int, default=20)

    args = parser.parse_args()
    return {
        "check": cmd_check,
        "preflight": cmd_preflight,
        "estimate": cmd_estimate,
        "hydrate-watchlist": cmd_hydrate_watchlist,
        "scan-watchlist": cmd_scan_watchlist,
        "fetch-transcripts": cmd_fetch_transcripts,
        "stats": cmd_stats,
    }[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
