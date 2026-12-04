"""Carousel (4:5, 1080x1350) for one service: cover, problem, solution, what you get, how it works, example, CTA."""
from pathlib import Path

import fx
import ui
from services import BRAND, SERVICES, plain
from ui import *

H4 = 900


def _wrap(cv, text, y, size, maxw=560, col=WHITE):
    for ln in sub_lines(cv, parse(text), size, maxw):
        tot = sum(w for _, _, w in ln) + cv.tw(" ", "lat", size) * (len(ln) - 1)
        x = W / 2 - tot / 2
        for w, acc, ww in ln:
            cv.text(x, y, w, "lat", size, CYAN if acc else col)
            x += ww + cv.tw(" ", "lat", size)
        y += size * 1.55
    return y


def _base(n, total, label, t=4.0):
    cv = Cv(H4)
    fx.aurora(cv, t + n)
    ui.header(cv, label, BRAND.upper())
    for i in range(total):
        cv.rr((W / 2 - total * 14 + i * 28, 868, W / 2 - total * 14 + i * 28 + 20, 872), 2, fill=CYAN if i == n else (255, 255, 255, 60))
    return cv


def slides(sv, niche, handle=""):
    idx = [s["id"] for s in SERVICES].index(sv["id"]) + 1
    T = 7
    out = []
    cv = _base(0, T, f"SERVICE {idx:02d}")
    for k in range(5, 0, -1):
        cv.ell(W / 2, 270, 96 + k * 9, outline=CYAN + (int(24 / k),), w=2)
    cv.ell(W / 2, 270, 90, fill=(255, 255, 255, 20), outline=CYAN + (200,), w=2.5)
    cv.ell(W / 2, 270, 62, fill=CYAN)
    icon(cv, sv["icon"], W / 2, 270, 32, INK)
    words = sv["title"].upper().split()
    mid = (len(words) + 1) // 2
    cv.text(W / 2, 460, " ".join(words[:mid]), "lat", 52 if len(" ".join(words[:mid])) < 12 else 42, WHITE, "mm")
    if words[mid:]:
        cv.text(W / 2, 525, " ".join(words[mid:]), "lat", 52 if len(" ".join(words[mid:])) < 12 else 42, CYAN, "mm")
    _wrap(cv, sv["hook"], 610, 28)
    fx.pill(cv, W / 2, 810, "SWIPE  >", 17, VIOLET, WHITE, 1)
    out.append(cv)
    cv = _base(1, T, "THE PROBLEM")
    cv.ell(W / 2, 210, 80, fill=PINK + (40,), outline=PINK, w=4)
    cv.line([(W / 2 - 30, 180), (W / 2 + 30, 240)], PINK, 9); cv.line([(W / 2 + 30, 180), (W / 2 - 30, 240)], PINK, 9)
    y = _wrap(cv, sv["problem"], 330, 29)
    for i, p in enumerate(sv["pains"]):
        yy = 560 + i * 90
        fx.glass(cv, (110, yy, 610, yy + 68), 34, 1, PINK)
        cv.ell(150, yy + 34, 16, fill=PINK)
        cv.line([(144, yy + 28), (156, yy + 40)], INK, 3); cv.line([(156, yy + 28), (144, yy + 40)], INK, 3)
        cv.text(185, yy + 34, p, "lat", 21, WHITE, "lm")
    out.append(cv)
    cv = _base(2, T, "THE SOLUTION")
    fx.pill(cv, W / 2, 150, "WHAT WE DO", 16, CYAN, INK, 1, solid=True)
    fx.glass(cv, (60, 220, 660, 640), 36, 1, CYAN, CYAN)
    cv.ell(W / 2, 320, 46, fill=CYAN)
    icon(cv, sv["icon"], W / 2, 320, 24, INK)
    _wrap(cv, sv["solve"], 410, 31, 500)
    out.append(cv)
    cv = _base(3, T, "WHAT YOU GET")
    for i, g in enumerate(sv["gets"]):
        y = 150 + i * 220
        fx.glass(cv, (60, y, 660, y + 180), 30, 1, CYAN)
        cv.ell(125, y + 90, 38, fill=CYAN)
        icon(cv, "check", 125, y + 90, 22, INK)
        yy = y + 90 - (len(sub_lines(cv, parse(g), 26, 440)) - 1) * 21
        for ln in sub_lines(cv, parse(g), 26, 440):
            x = 185
            for w, acc, ww in ln:
                cv.text(x, yy, w, "lat", 26, CYAN if acc else WHITE, "lm")
                x += ww + cv.tw(" ", "lat", 26)
            yy += 42
    out.append(cv)
    cv = _base(4, T, "HOW IT WORKS")
    cv.line([(130, 215), (130, 705)], (255, 255, 255, 50), 3)
    for i, (lab, _) in enumerate(sv["steps"]):
        y = 150 + i * 220
        fx.glass(cv, (190, y, 660, y + 150), 28)
        cv.ell(130, y + 75, 38, fill=CYAN)
        cv.text(130, y + 75, str(i + 1), "lat", 34, INK, "mm")
        cv.text(225, y + 75, lab, "lat", 26, WHITE, "lm")
    out.append(cv)
    cv = _base(5, T, "EXAMPLE")
    fx.pill(cv, W / 2, 130, "EXAMPLE · " + niche.upper(), 16, AMBER, INK, 1, solid=True)
    for i, (lab, txt, c) in enumerate((("BEFORE", sv["before"], PINK), ("AFTER", sv["after"], CYAN))):
        y = 200 + i * 270
        fx.glass(cv, (60, y, 660, y + 220), 30, 1, c, c)
        cv.text(95, y + 38, lab, "lat", 18, c)
        _wrap(cv, txt, y + 80, 29, 500)
    cv.text(W / 2, 780, "ILLUSTRATIVE EXAMPLE", "lat", 12, MUTE, "mm")
    out.append(cv)
    cv = _base(6, T, "LET'S TALK")
    early = bool(sv.get("cta"))
    fx.glass(cv, (70, 170, 650, 690), 40, 1, CYAN, CYAN)
    cv.ell(W / 2, 270, 52, fill=CYAN)
    icon(cv, "bolt", W / 2, 270, 28, INK)
    cv.text(W / 2, 370, "INSTA AUTOMATION AI", "lat", 32, WHITE, "mm")
    cv.text(W / 2, 415, "Your content. On autopilot.", "latm", 19, MUTE, "mm")
    fx.pill(cv, W / 2, 500, "DM  " + ("EARLY" if early else "AUTOMATE"), 28, CYAN, INK, 1, solid=True)
    if handle:
        cv.text(W / 2, 565, "@" + handle, "lat", 20, CYAN, "mm")
    fx.pill(cv, W / 2, 630, "FOLLOW  ·  SAVE  ·  SHARE", 14, VIOLET, WHITE, 1)
    out.append(cv)
    return out


def render(sv, niche, out_dir, handle=""):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, cv in enumerate(slides(sv, niche, handle)):
        p = out_dir / f"slide_{i + 1:02d}.jpg"
        cv.out(1.5).save(p, quality=92)
        paths.append(str(p))
    return paths
