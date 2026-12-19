#!/usr/bin/env python3
"""Print Instagram reel numbers from data/performance.json (read only). Run from anywhere in the repo.

    python3 .claude/skills/ig-reach/scripts/ig_numbers.py [--last 15] [--file PATH]
    python3 .claude/skills/ig-reach/scripts/ig_numbers.py --upcoming 15    # hooks of the next reels, to plan a test
"""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from statistics import StatisticsError, correlation, median

IST = timezone(timedelta(hours=5, minutes=30))
MATURE_H = 48      # younger reels are still being shown to new people
HIT = 3            # a hit = this many times the baseline
ROOT = Path(__file__).resolve().parents[4]


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    updated = datetime.fromisoformat(data["updated"])
    reels = []
    for vid, v in data["videos"].items():
        ig = (v.get("platforms") or {}).get("instagram") or {}
        if not ig.get("reach") or not v.get("posted_at"):
            continue
        at = datetime.fromisoformat(v["posted_at"])
        secs, avg = v.get("seconds"), ig.get("avg_seconds")
        reels.append({
            "id": vid, "title": v["title"], "label": v.get("label") or "?", "at": at.astimezone(IST),
            "age_h": (updated - at).total_seconds() / 3600, "reach": ig["reach"], "views": ig.get("views") or 0,
            "avg": avg, "watch": 100 * avg / secs if avg and secs else None, "skip": ig.get("skip_pct"),
            "shares": ig.get("shares") or 0, "saved": ig.get("saved") or 0, "comments": ig.get("comments") or 0,
        })
    return updated, sorted(reels, key=lambda r: r["at"])


def med(rows, key):
    vals = [r[key] for r in rows if r[key] is not None]
    return median(vals) if vals else None


def ranks(vals):
    return [sum(o < v for o in vals) + (sum(o == v for o in vals) - 1) / 2 for v in vals]


def tracks_reach(rows, key):
    """Rank correlation with reach: +1 always rises together, 0 no link, -1 always opposite."""
    rows = [r for r in rows if r[key] is not None]
    try:
        return f"{correlation(ranks([r[key] for r in rows]), ranks([r['reach'] for r in rows])):+.2f} (n={len(rows)})"
    except StatisticsError:
        return "too few reels"


def upcoming(n):
    """Made but unposted reels with a slot still to come. Slots can move when the queue is re-planned."""
    hist = json.loads((ROOT / "data" / "history.json").read_text(encoding="utf-8"))["videos"]
    now = f"{datetime.now(IST):%Y-%m-%d %H:%M}"
    rows = [(v["slot"], v) for v in hist if v.get("channel") == "kids_stories" and (v.get("slot") or "") >= now
            and "instagram" not in (v.get("posted") or {}) and v.get("status") != "dropped"]
    for slot, v in sorted(rows, key=lambda x: x[0])[:n]:
        print(f"{slot}  {v['id']}  {v.get('hook') or '-'}")
    if not rows:
        print("No upcoming reels have a slot yet.")


def fmt(x, unit=""):
    return "-" if x is None else f"{x:.0f}{unit}"


def summary(rows):
    return (f"n={len(rows)}  reach {fmt(med(rows, 'reach'))}  watched {fmt(med(rows, 'avg'), ' s')} "
            f"({fmt(med(rows, 'watch'), '%')})  left in 3 s {fmt(med(rows, 'skip'), '%')}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--last", type=int, default=15)
    ap.add_argument("--file", default=ROOT / "data" / "performance.json")
    ap.add_argument("--upcoming", type=int, metavar="N", help="only list the hooks of the next N queued reels")
    a = ap.parse_args()
    if a.upcoming:
        return upcoming(a.upcoming)
    updated, reels = load(a.file)
    old = (datetime.now(timezone.utc) - updated).total_seconds() / 3600
    print(f"Data from {updated.astimezone(IST):%Y-%m-%d %H:%M} IST, {old:.0f} h old{'  ** STALE **' if old > 36 else ''}")
    if not reels:
        print("No Instagram numbers in the file.")
        return
    mature = [r for r in reels if r["age_h"] >= MATURE_H]
    base_rows = mature[-10:] or reels
    base = med(base_rows, "reach")
    print(f"\nBASELINE, medians of the last {len(base_rows)} reels at least {MATURE_H} h old:\n  {summary(base_rows)}")
    total = sum(r["reach"] for r in reels)
    print(f"All {len(reels)} reels: shares {sum(r['shares'] for r in reels)}, saves {sum(r['saved'] for r in reels)}, "
          f"comments {sum(r['comments'] for r in reels)}, on {total} reach")

    print(f"\nLAST {a.last} REELS (~ = under {MATURE_H} h old, still moving)")
    print("posted        reach  x base  watched      left 3s  shares  title")
    for r in reels[-a.last:]:
        print(f"{r['at']:%m-%d %H:%M}{'~' if r['age_h'] < MATURE_H else ' '} {r['reach']:>6}  {r['reach'] / base:>5.1f}x  "
              f"{fmt(r['avg'], 's'):>4} {fmt(r['watch'], '%'):>5}  {fmt(r['skip'], '%'):>6}  {r['shares']:>6}  {r['title']}")

    hits = [r for r in reels if r["reach"] >= HIT * base]
    rest = [r for r in reels if r["reach"] < HIT * base]
    print(f"\nHITS ({HIT}x baseline or more) against the rest, medians\n  hits: {summary(hits)}\n  rest: {summary(rest)}")
    print("\nWHAT MOVES WITH REACH (+1 together, 0 no link, -1 opposite; a link is not proof of cause)")
    for name, k in (("seconds watched", "avg"), ("% watched", "watch"), ("% left in 3 s", "skip")):
        print(f"  {name}: {tracks_reach(reels, k)}")
    skips = [r for r in reels if r["skip"] is not None]
    for name, lo, hi in (("under 33% left", 0, 33.5), ("33-42% left", 33.5, 42), ("over 42% left", 42, 101)):
        rows = [r for r in skips if lo <= r["skip"] < hi]
        if rows:
            print(f"  {name}: {summary(rows)}  above baseline: {sum(r['reach'] > base for r in rows)} of {len(rows)}")

    for name, key in (("SLOT (IST hour)", lambda r: f"{r['at']:%H}:00"), ("STORY TYPE", lambda r: r["label"])):
        groups = {}
        for r in reels:
            groups.setdefault(key(r), []).append(r)
        print(f"\nBY {name}, medians (under 5 reels proves nothing)")
        for g, rows in sorted(groups.items(), key=lambda kv: -med(kv[1], "reach")):
            print(f"  {g}: {summary(rows)}")


if __name__ == "__main__":
    main()
