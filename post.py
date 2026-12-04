"""Insta Automation AI daily auto-poster (Instagram only). Every post explains ONE of our services in Hinglish, with an illustrative example.
Plan per day (4 posts): reel, reel, carousel, reel.  python post.py [--dry-run] [--force reel|carousel] [--service id] [--fake] [--diagnose] [--reset]"""
import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import car
import ig
import make
import scenes
import services

STATE = Path(__file__).parent / "state.json"
PLAN = ["reel", "reel", "carousel", "reel"]
MAX_DAY = int(os.getenv("IAA_MAX_PER_DAY") or len(PLAN))


def load():
    try:
        return json.loads(STATE.read_text())
    except Exception:
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", choices=["reel", "carousel"])
    ap.add_argument("--service")
    ap.add_argument("--diagnose", action="store_true")
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--reset", action="store_true")
    a = ap.parse_args()
    if a.diagnose:
        ig.diagnose()
        return
    if a.reset:
        STATE.write_text("{}")
        print("state reset")
        return
    st = load()
    today = (datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")
    if st.get("day") != today:
        st["day"], st["count"] = today, 0
    if st["count"] >= MAX_DAY and not a.force:
        print(f"Already posted {st['count']} today. Nothing to do.")
        return
    kind = a.force or PLAN[st["count"] % len(PLAN)]
    scenes.HANDLE = os.getenv("IAA_HANDLE", "")
    sv, niche = services.pick(st)
    if a.service:
        sv = services.BY_ID[a.service]
    print(f"{kind.upper()}: {sv['title']} ({niche})")
    if kind == "reel":
        v = services.video(sv, niche)
        mp4 = make.render(v, a.fake, Path("/tmp/iaa_tmp") / v["id"])
        cap = v["caption"] + "\n\n" + v["tags"]
        if a.dry_run:
            print("DRY RUN, not posting:", mp4)
            return
        pid = ig.reel(str(mp4), cap)
    else:
        paths = car.render(sv, niche, make.OUT / f"car_{sv['id']}", scenes.HANDLE)
        cap = services.caption(sv, niche) + "\n\n" + services.hashtags(sv)
        if a.dry_run:
            print("DRY RUN, not posting:", len(paths), "slides")
            return
        pid = ig.carousel(paths, cap)
    st["count"] += 1
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1))
    print("POSTED", kind, pid)


if __name__ == "__main__":
    try:
        main()
    except ig.TokenError as ex:
        print("TOKEN PROBLEM:", ex, file=sys.stderr)
        sys.exit(1)
