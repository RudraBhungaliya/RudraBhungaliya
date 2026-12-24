#!/usr/bin/env python3
"""Fetch live Codeforces, LeetCode, and GitHub stats for RudraBhungaliya and render telemetry SVGs."""

import json
import math
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional
from xml.etree import ElementTree as ET

CP_HANDLE = "metarudra28"
GH_USER = "RudraBhungaliya"
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
CP_OUT = ASSETS_DIR / "cp-telemetry.svg"
GH_OUT = ASSETS_DIR / "github-telemetry.svg"

BG_TOP = "#070b14"
BG_BOT = "#050810"
CARD = "#0c1220"
CARD_INNER = "#0f172a"
BORDER = "#1b263b"
BORDER_HI = "#2d3d5c"
TEXT = "#f1f5f9"
MUTED = "#94a3b8"
DIM = "#64748b"

CYAN = "#38bdf8"
VIOLET = "#a78bfa"
EMERALD = "#34d399"
AMBER = "#fbbf24"
ROSE = "#fb7185"

FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def get_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; GitHubAction/1.0)"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", "ignore")


def get_json(url: str, data: Optional[dict] = None) -> dict:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; GitHubAction/1.0)"}
    body = None
    if data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_codeforces(handle: str) -> dict:
    info = get_json(f"https://codeforces.com/api/user.info?handles={handle}")["result"][0]
    rating_hist = get_json(f"https://codeforces.com/api/user.rating?handle={handle}")["result"]
    subs = get_json(f"https://codeforces.com/api/user.status?handle={handle}")["result"]

    solved = {
        (s["problem"].get("contestId"), s["problem"].get("index"))
        for s in subs
        if s.get("verdict") == "OK"
    }
    ratings = [r["newRating"] for r in rating_hist]
    if len(ratings) > 12:
        pts = [ratings[int(i * (len(ratings) - 1) / 11)] for i in range(12)]
    else:
        pts = ratings or [info.get("rating", 0)]

    return {
        "rating": info.get("rating", 0),
        "maxRating": info.get("maxRating", 0),
        "rank": (info.get("maxRank") or info.get("rank") or "rated").upper(),
        "contests": len(rating_hist),
        "solved": len(solved),
        "curve": pts,
    }


def fetch_leetcode(handle: str) -> dict:
    query = """
    query($username: String!) {
      matchedUser(username: $username) {
        submitStats {
          acSubmissionNum { difficulty count }
        }
      }
      userContestRanking(username: $username) {
        rating
        attendedContestsCount
        topPercentage
        badge { name }
      }
      userContestRankingHistory(username: $username) {
        attended
        rating
      }
    }
    """
    res = get_json(
        "https://leetcode.com/graphql",
        {"query": query, "variables": {"username": handle}},
    )["data"]

    ac_map = {
        row["difficulty"]: row["count"]
        for row in res["matchedUser"]["submitStats"]["acSubmissionNum"]
    }
    ranking = res.get("userContestRanking") or {}
    hist = [
        x["rating"]
        for x in (res.get("userContestRankingHistory") or [])
        if x.get("attended")
    ]
    curr_rating = round(ranking.get("rating") or (hist[-1] if hist else 0))
    max_rating = max([round(max(hist)) if hist else 0, curr_rating])
    badge_name = ((ranking.get("badge") or {}).get("name") or "GUARDIAN").upper()
    badge_label = "MAX GUARDIAN" if (max_rating >= 2100 and badge_name == "KNIGHT") else badge_name

    return {
        "rating": curr_rating,
        "maxRating": max_rating,
        "contests": ranking.get("attendedContestsCount") or len(hist),
        "topPct": ranking.get("topPercentage") or 0,
        "badge": badge_label,
        "total": ac_map.get("All", 0),
        "easy": ac_map.get("Easy", 0),
        "medium": ac_map.get("Medium", 0),
        "hard": ac_map.get("Hard", 0),
    }


def _parse_contrib_page(url: str) -> tuple[int, dict[str, int], dict[str, int]]:
    html = get_text(url)
    tot_m = re.search(r"([\d,]+)\s+contributions?\s+in\s+(?:the\s+last\s+year|\d{4})", html)
    tot = int(tot_m.group(1).replace(",", "")) if tot_m else 0

    id_to_date = dict(
        re.findall(r'id="(contribution-day-component-\d+-\d+)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html)
    )
    if not id_to_date:
        pairs = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*id="(contribution-day-component-\d+-\d+)"', html)
        id_to_date = {i: d for d, i in pairs}

    id_to_level = dict(
        re.findall(r'id="(contribution-day-component-\d+-\d+)"[^>]*data-level="(\d+)"', html)
    )
    if not id_to_level:
        pairs = re.findall(r'data-level="(\d+)"[^>]*id="(contribution-day-component-\d+-\d+)"', html)
        id_to_level = {i: l for l, i in pairs}

    tips = re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>([^<]+)<', html)
    counts: dict[str, int] = {}
    levels: dict[str, int] = {}
    for cid, txt in tips:
        d = id_to_date.get(cid)
        if not d:
            continue
        m = re.match(r"(\d+)\s+contributions?", txt.strip())
        counts[d] = int(m.group(1)) if m else 0
        levels[d] = int(id_to_level.get(cid, "0"))
    return tot, counts, levels


def fmt_short(date_str: str) -> str:
    if not date_str:
        return "-"
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%b %-d")


def fetch_github_stats(username: str) -> dict:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    cur_year = datetime.now(timezone.utc).year

    rolling_tot, rolling_counts, rolling_levels = _parse_contrib_page(
        f"https://github.com/users/{username}/contributions"
    )

    all_counts: dict[str, int] = {}
    yearly: dict[int, int] = {}
    for y in range(2023, cur_year + 1):
        t, c, _ = _parse_contrib_page(
            f"https://github.com/users/{username}/contributions?from={y}-01-01&to={y}-12-31"
        )
        yearly[y] = t
        for d, v in c.items():
            if d <= today:
                all_counts[d] = v

    dates = sorted(all_counts.keys())
    longest = 0
    longest_range = ("", "")
    run = 0
    run_start = ""
    for d in dates:
        if all_counts[d] > 0:
            if run == 0:
                run_start = d
            run += 1
            if run > longest:
                longest = run
                longest_range = (run_start, d)
        else:
            run = 0

    idx = len(dates) - 1
    if idx >= 0 and all_counts[dates[idx]] == 0 and idx > 0 and all_counts[dates[idx - 1]] > 0:
        idx -= 1
    curr_streak = 0
    curr_end = dates[idx] if idx >= 0 else ""
    curr_start = ""
    while idx >= 0 and all_counts[dates[idx]] > 0:
        curr_streak += 1
        curr_start = dates[idx]
        idx -= 1

    peak_date, peak_count = max(all_counts.items(), key=lambda x: x[1]) if all_counts else ("", 0)
    active_rolling = sum(1 for d, v in rolling_counts.items() if d <= today and v > 0)

    return {
        "all_time": sum(yearly.values()),
        "rolling_total": rolling_tot,
        "yearly": yearly,
        "current_streak": curr_streak,
        "current_range": (curr_start, curr_end),
        "longest_streak": longest,
        "longest_range": longest_range,
        "peak_date": peak_date,
        "peak_count": peak_count,
        "active_days": active_rolling,
        "rolling_counts": rolling_counts,
        "rolling_levels": rolling_levels,
    }


def pill(x: float, y: float, text: str, color: str, bg: str = "#0e172a") -> str:
    pw = max(62, len(text) * 6.8 + 18)
    return f"""
  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{pw:.1f}" height="21" rx="10.5" fill="{bg}" stroke="{color}" stroke-width="0.9" stroke-opacity="0.7"/>
    <text x="{pw/2:.1f}" y="14" text-anchor="middle" fill="{color}" font-family="{FONT_MONO}" font-size="9.5" font-weight="700">{esc(text)}</text>
  </g>"""


def render_cp_svg(cf: dict, lc: dict) -> str:
    w, h = 880, 290
    cf_pts = cf["curve"]
    px0, px1 = 44, 398
    py0, py1 = 194, 112
    r_min = max(0, min(cf_pts) - 100)
    r_max = max(max(cf_pts) + 120, 1750)

    coords = []
    for i, val in enumerate(cf_pts):
        x = px0 + (px1 - px0) * (i / max(1, len(cf_pts) - 1))
        y = py0 - (py0 - py1) * ((val - r_min) / max(1, r_max - r_min))
        coords.append((round(x, 1), round(y, 1)))

    line_d = "M " + " L ".join(f"{x},{y}" for x, y in coords)
    area_d = f"M {coords[0][0]},{py0} " + " ".join(f"L {x},{y}" for x, y in coords) + f" L {coords[-1][0]},{py0} Z"
    y_1600 = round(py0 - (py0 - py1) * ((1600 - r_min) / max(1, r_max - r_min)), 1)
    y_1200 = round(py0 - (py0 - py1) * ((1200 - r_min) / max(1, r_max - r_min)), 1)
    lx, ly = coords[-1]

    cx, cy, rad = 516, 152, 42
    def pt(deg: float):
        a = math.radians(deg)
        return round(cx + rad * math.cos(a), 1), round(cy + rad * math.sin(a), 1)

    sx, sy = pt(145)
    ex, ey = pt(35)
    frac = min(0.96, max(0.25, lc["maxRating"] / 2500))
    ax, ay = pt(145 + 250 * frac)

    lc_total = max(1, lc["total"])
    mh_pct = round(100 * (lc["medium"] + lc["hard"]) / lc_total)

    badge_w = max(62, len(lc["badge"]) * 6.8 + 18)
    top_text = f"TOP {lc['topPct']:.2f}%"
    top_w = max(62, len(top_text) * 6.8 + 18)
    top_x = round(838 - top_w, 1)
    badge_x = round(top_x - badge_w - 8, 1)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img">
  <defs>
    <pattern id="cp-dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="0.85" fill="#1e293b" opacity="0.7"/>
    </pattern>
    <clipPath id="cp-clip">
      <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15"/>
    </clipPath>
    <linearGradient id="cp-sweep-edge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="cp-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
    <linearGradient id="cp-rail" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/>
      <stop offset="25%" stop-color="{CYAN}" stop-opacity="0.9"/>
      <stop offset="55%" stop-color="{VIOLET}" stop-opacity="0.9"/>
      <stop offset="80%" stop-color="{EMERALD}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="cp-g1" cx="15%" cy="10%" r="55%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cp-g2" cx="88%" cy="85%" r="55%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <filter id="cp-glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.6" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <linearGradient id="cf-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0.0"/>
    </linearGradient>
    <linearGradient id="lc-arc" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="100%" stop-color="{ROSE}"/>
    </linearGradient>
  </defs>

  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="url(#cp-bg)" stroke="{BORDER}" stroke-width="1"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#cp-dots)"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#cp-g1)"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#cp-g2)"/>
  <rect x="48" y="0.5" width="{w-96}" height="1.8" fill="url(#cp-rail)"/>
  <g clip-path="url(#cp-clip)">
    <rect x="-180" y="0.5" width="180" height="2" fill="url(#cp-sweep-edge)" filter="url(#cp-glow)">
      <animate attributeName="x" values="-180;{w}" dur="5.2s" repeatCount="indefinite"/>
    </rect>
  </g>

  <rect x="24" y="22" width="398" height="196" rx="11" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="42" y="46" fill="{TEXT}" font-family="{FONT_MONO}" font-size="13" font-weight="700">Codeforces</text>
  {pill(318, 30, cf["rank"], CYAN, "#0c2238")}

  <text x="42" y="81" fill="{CYAN}" font-family="{FONT_MONO}" font-size="28" font-weight="700">{cf["rating"]}</text>
  <text x="122" y="74" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">peak {cf["maxRating"]} · @{CP_HANDLE}</text>
  <text x="122" y="89" fill="{DIM}" font-family="{FONT_MONO}" font-size="10">{cf["contests"]} contests · {cf["solved"]:,} solved</text>

  <line x1="{px0}" y1="{y_1600}" x2="{px1}" y2="{y_1600}" stroke="{CYAN}" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.55"/>
  <text x="{px0}" y="{y_1600 - 4}" fill="{CYAN}" font-family="{FONT_MONO}" font-size="8.5">1600 · Expert</text>
  <line x1="{px0}" y1="{y_1200}" x2="{px1}" y2="{y_1200}" stroke="{BORDER_HI}" stroke-width="0.8" stroke-dasharray="3 3" opacity="0.7"/>
  <text x="{px0}" y="{y_1200 - 4}" fill="{DIM}" font-family="{FONT_MONO}" font-size="8.5">1200</text>

  <path d="{area_d}" fill="url(#cf-fill)"/>
  <path id="cf-line" d="{line_d}" fill="none" stroke="{CYAN}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
  {"".join(f'<circle cx="{x}" cy="{y}" r="2.1" fill="{CYAN}" opacity="0.75"/>' for x, y in coords[:-1])}
  <circle r="3.2" fill="#ffffff" filter="url(#cp-glow)">
    <animateMotion dur="4.2s" repeatCount="indefinite">
      <mpath href="#cf-line"/>
    </animateMotion>
  </circle>
  <circle cx="{lx}" cy="{ly}" r="4.5" fill="{CYAN}" stroke="{BG_TOP}" stroke-width="1.5"/>
  <circle cx="{lx}" cy="{ly}" r="4.5" fill="none" stroke="{CYAN}" stroke-width="1.5">
    <animate attributeName="r" values="4.5;12;4.5" dur="2.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.9;0;0.9" dur="2.2s" repeatCount="indefinite"/>
  </circle>

  <rect x="438" y="22" width="418" height="196" rx="11" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="456" y="46" fill="{TEXT}" font-family="{FONT_MONO}" font-size="13" font-weight="700">LeetCode</text>
  {pill(badge_x, 30, lc["badge"], AMBER, "#281c08")}
  {pill(top_x, 30, top_text, ROSE, "#2b121b")}

  <text x="456" y="81" fill="{AMBER}" font-family="{FONT_MONO}" font-size="28" font-weight="700">{lc["maxRating"]}</text>
  <text x="538" y="74" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">max · curr {lc["rating"]} · @{CP_HANDLE}</text>
  <text x="538" y="89" fill="{DIM}" font-family="{FONT_MONO}" font-size="10">{lc["contests"]} contests · {lc["total"]} solved</text>

  <path d="M {sx},{sy} A {rad},{rad} 0 1 1 {ex},{ey}" fill="none" stroke="#182238" stroke-width="7" stroke-linecap="round"/>
  <path d="M {sx},{sy} A {rad},{rad} 0 1 1 {ax},{ay}" fill="none" stroke="url(#lc-arc)" stroke-width="7" stroke-linecap="round"/>
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" fill="{TEXT}" font-family="{FONT_MONO}" font-size="14" font-weight="700">{lc["total"]}</text>
  <text x="{cx}" y="{cy + 18}" text-anchor="middle" fill="{DIM}" font-family="{FONT_MONO}" font-size="8.5">SOLVED</text>

  <text x="582" y="127" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="10">Easy</text>
  <rect x="634" y="118" width="164" height="8" rx="4" fill="#172033"/>
  <rect x="634" y="118" width="{round(164*(lc['easy']/lc_total),1)}" height="8" rx="4" fill="{EMERALD}"/>
  <text x="812" y="126" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" font-weight="600">{lc["easy"]}</text>

  <text x="582" y="153" fill="{AMBER}" font-family="{FONT_MONO}" font-size="10">Med</text>
  <rect x="634" y="144" width="164" height="8" rx="4" fill="#172033"/>
  <rect x="634" y="144" width="{round(164*(lc['medium']/lc_total),1)}" height="8" rx="4" fill="{AMBER}"/>
  <text x="812" y="152" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" font-weight="600">{lc["medium"]}</text>

  <text x="582" y="179" fill="{ROSE}" font-family="{FONT_MONO}" font-size="10">Hard</text>
  <rect x="634" y="170" width="164" height="8" rx="4" fill="#172033"/>
  <rect x="634" y="170" width="{round(164*(lc['hard']/lc_total),1)}" height="8" rx="4" fill="{ROSE}"/>
  <text x="812" y="178" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10" font-weight="600">{lc["hard"]}</text>

  <text x="582" y="202" fill="{DIM}" font-family="{FONT_MONO}" font-size="9">{mh_pct}% medium + hard problems</text>

  <rect x="24" y="230" width="268" height="40" rx="9" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="40" y="254" fill="{VIOLET}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CodeChef · Max 4-Star (1910)</text>

  <rect x="306" y="230" width="268" height="40" rx="9" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="322" y="254" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">1,500+ Solved (CF · LC · CC · CSES)</text>

  <rect x="588" y="230" width="268" height="40" rx="9" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="604" y="254" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11" font-weight="700">ICPC &amp; Meta Hacker Cup</text>
</svg>
"""
    ET.fromstring(svg)
    return svg


def render_github_svg(gh: dict) -> str:
    w, h = 880, 306
    # 3 KPI Cards across top: x=24 (w=266), x=307 (w=266), x=590 (w=266)
    # Bottom heatmap panel: x=24, y=154, w=832, h=130

    # Build 53-week x 7-day grid from rolling_counts / rolling_levels
    sorted_dates = sorted(gh["rolling_counts"].keys())
    # Pad first week to Sunday (weekday(): Mon=0..Sun=6 -> Sun=0..Sat=6 via (wd+1)%7)
    cells_svg = []
    if sorted_dates:
        first_dt = datetime.strptime(sorted_dates[0], "%Y-%m-%d")
        offset = (first_dt.weekday() + 1) % 7
        level_colors = {
            0: "#111a2e",
            1: "#0e3b5c",
            2: "#0284c7",
            3: "#38bdf8",
            4: "#34d399",
        }
        gx0, gy0 = 42, 184
        step = 15.0  # 53 * 15 = 795 -> fits cleanly inside 42..837!
        size = 11.2
        for idx, d in enumerate(sorted_dates):
            pos = idx + offset
            col = pos // 7
            row = pos % 7
            if col >= 53:
                continue
            lvl = gh["rolling_levels"].get(d, 0)
            fill = level_colors.get(lvl, "#111a2e")
            cx = round(gx0 + col * step, 1)
            cy = round(gy0 + row * 12.6, 1)
            op = "0.72" if lvl == 0 else "0.95"
            cells_svg.append(
                f'<rect x="{cx}" y="{cy}" width="{size}" height="{size - 1.2:.1f}" rx="2.3" fill="{fill}" opacity="{op}"/>'
            )

    c_start, c_end = gh["current_range"]
    c_sub = f"{fmt_short(c_start)} – {fmt_short(c_end)}" if gh["current_streak"] > 0 else "ready to start"
    l_start, l_end = gh["longest_range"]
    l_sub = f"{fmt_short(l_start)} – {fmt_short(l_end)}" if gh["longest_streak"] > 0 else "-"

    # Circular streak ring around current streak (cx=440, cy=79, r=32)
    scx, scy, srad = 440, 81, 30
    circ = round(2 * math.pi * srad, 1)
    streak_frac = min(1.0, max(0.12, gh["current_streak"] / max(1, gh["longest_streak"], 60)))
    dash_off = round(circ * (1 - streak_frac), 1)

    years_str = " · ".join(f"{y}: {v:,}" for y, v in sorted(gh["yearly"].items()) if v > 0)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img">
  <defs>
    <pattern id="gh-dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="0.85" fill="#1e293b" opacity="0.7"/>
    </pattern>
    <clipPath id="gh-clip">
      <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15"/>
    </clipPath>
    <clipPath id="hm-clip">
      <rect x="42" y="182" width="796" height="92" rx="4"/>
    </clipPath>
    <linearGradient id="gh-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{BG_TOP}"/>
      <stop offset="100%" stop-color="{BG_BOT}"/>
    </linearGradient>
    <linearGradient id="gh-rail" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{EMERALD}" stop-opacity="0.9"/>
      <stop offset="65%" stop-color="{CYAN}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="gh-sweep-edge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{AMBER}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="streak-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{AMBER}"/>
      <stop offset="100%" stop-color="{ROSE}"/>
    </linearGradient>
    <linearGradient id="hm-scan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{CYAN}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="gh-g1" cx="15%" cy="15%" r="55%">
      <stop offset="0%" stop-color="{EMERALD}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{EMERALD}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="gh-g2" cx="85%" cy="80%" r="55%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <filter id="gh-glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="2.6" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="url(#gh-bg)" stroke="{BORDER}" stroke-width="1"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#gh-dots)"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#gh-g1)"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="15" fill="url(#gh-g2)"/>
  <rect x="48" y="0.5" width="{w-96}" height="1.8" fill="url(#gh-rail)"/>
  <g clip-path="url(#gh-clip)">
    <rect x="-180" y="0.5" width="180" height="2" fill="url(#gh-sweep-edge)" filter="url(#gh-glow)">
      <animate attributeName="x" values="-180;{w}" dur="5.2s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- CARD 1: TOTAL CONTRIBUTIONS -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-2.5; 0,0" dur="4.6s" begin="0s" repeatCount="indefinite"/>
    <rect x="24" y="22" width="266" height="118" rx="11" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
    <rect x="25" y="22" width="264" height="2.4" rx="1.2" fill="{EMERALD}" opacity="0.9"/>
    <text x="42" y="46" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">TOTAL CONTRIBUTIONS</text>
    <circle cx="272" cy="42" r="3.2" fill="{EMERALD}">
      <animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/>
    </circle>
    <text x="42" y="88" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="32" font-weight="800">{gh["all_time"]:,}</text>
    <text x="42" y="109" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10.5">{gh["rolling_total"]:,} in last 12 months</text>
    <text x="42" y="126" fill="{DIM}" font-family="{FONT_MONO}" font-size="9.5">{gh["active_days"]} active days · all-time</text>
  </g>

  <!-- CARD 2: CURRENT STREAK (FLAME RING) -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-2.5; 0,0" dur="4.6s" begin="-1.5s" repeatCount="indefinite"/>
    <rect x="307" y="22" width="266" height="118" rx="11" fill="{CARD}" stroke="{AMBER}" stroke-width="1" stroke-opacity="0.55"/>
    <rect x="308" y="22" width="264" height="2.4" rx="1.2" fill="{AMBER}" opacity="0.95"/>
    <text x="325" y="46" fill="{AMBER}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">CURRENT STREAK</text>
    <text x="555" y="46" text-anchor="end" fill="{MUTED}" font-family="{FONT_MONO}" font-size="9.5">{esc(c_sub)}</text>

    <!-- Animated ring -->
    <circle cx="{scx}" cy="{scy + 4}" r="{srad}" fill="none" stroke="#182238" stroke-width="6"/>
    <circle cx="{scx}" cy="{scy + 4}" r="{srad}" fill="none" stroke="url(#streak-grad)" stroke-width="6" stroke-linecap="round" stroke-dasharray="{circ}" stroke-dashoffset="{dash_off}" transform="rotate(-90 {scx} {scy + 4})" filter="url(#gh-glow)">
      <animate attributeName="opacity" values="0.85;1;0.85" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="{scx}" y="{scy + 9}" text-anchor="middle" fill="{TEXT}" font-family="{FONT_MONO}" font-size="20" font-weight="800">{gh["current_streak"]}</text>
    <text x="{scx}" y="{scy + 22}" text-anchor="middle" fill="{AMBER}" font-family="{FONT_MONO}" font-size="8" font-weight="700">DAYS</text>

    <text x="325" y="126" fill="{DIM}" font-family="{FONT_MONO}" font-size="9.5">live daily cadence</text>
    <text x="555" y="126" text-anchor="end" fill="{AMBER}" font-family="{FONT_MONO}" font-size="9.5" font-weight="600">ACTIVE</text>
  </g>

  <!-- CARD 3: LONGEST STREAK & PEAK DAY -->
  <g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-2.5; 0,0" dur="4.6s" begin="-3.0s" repeatCount="indefinite"/>
    <rect x="590" y="22" width="266" height="118" rx="11" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
    <rect x="591" y="22" width="264" height="2.4" rx="1.2" fill="{CYAN}" opacity="0.9"/>
    <text x="608" y="46" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700">LONGEST STREAK</text>
    <text x="838" y="46" text-anchor="end" fill="{CYAN}" font-family="{FONT_MONO}" font-size="9.5">{esc(l_sub)}</text>
    <text x="608" y="88" fill="{CYAN}" font-family="{FONT_MONO}" font-size="32" font-weight="800">{gh["longest_streak"]}d</text>
    <text x="608" y="109" fill="{TEXT}" font-family="{FONT_MONO}" font-size="10.5">Peak day: {gh["peak_count"]} commits</text>
    <text x="608" y="126" fill="{DIM}" font-family="{FONT_MONO}" font-size="9.5">best output on {esc(fmt_short(gh["peak_date"]))}</text>
  </g>

  <!-- BOTTOM PANEL: 52-WEEK LIVE HEATMAP -->
  <rect x="24" y="154" width="832" height="130" rx="11" fill="{CARD}" stroke="{BORDER_HI}" stroke-width="1"/>
  <text x="42" y="173" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10" font-weight="600">52-WEEK ACTIVITY PULSE</text>
  <text x="838" y="173" text-anchor="end" fill="{DIM}" font-family="{FONT_MONO}" font-size="9.5">{esc(years_str)}</text>

  <g clip-path="url(#hm-clip)">
    {"".join(cells_svg)}
    <rect x="-70" y="182" width="68" height="92" fill="url(#hm-scan)">
      <animate attributeName="x" values="-70;860" dur="6.5s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""
    ET.fromstring(svg)
    return svg


def main() -> None:
    cf = fetch_codeforces(CP_HANDLE)
    lc = fetch_leetcode(CP_HANDLE)
    cp_svg = render_cp_svg(cf, lc)
    CP_OUT.write_text(cp_svg, encoding="utf-8")
    print(f"Updated {CP_OUT} (CF={cf['rating']}/{cf['maxRating']}, LC={lc['rating']}/{lc['maxRating']} {lc['total']} AC)")

    gh = fetch_github_stats(GH_USER)
    gh_svg = render_github_svg(gh)
    GH_OUT.write_text(gh_svg, encoding="utf-8")
    print(f"Updated {GH_OUT} (all_time={gh['all_time']}, rolling={gh['rolling_total']}, streak={gh['current_streak']}/{gh['longest_streak']})")


if __name__ == "__main__":
    main()
