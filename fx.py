"""Modern look for Insta Automation AI: animated aurora background, glass cards, UI mock-ups that animate (calendar, feed, chat, report ...).
All components take t = seconds into the scene and draw on a ui.Cv (720x1280 for reels)."""
import math

import numpy as np
from PIL import Image

import ui
from ui import *

_SPR = {}


def _blob(r, col):
    k = (r, col)
    if k not in _SPR:
        d = int(2 * r * S)
        y, x = np.ogrid[:d, :d]
        dist = np.sqrt((x - d / 2) ** 2 + (y - d / 2) ** 2) / (d / 2)
        a = np.clip(1 - dist, 0, 1) ** 2.2 * 92
        _SPR[k] = (Image.new("RGB", (d, d), col), Image.fromarray(a.astype("uint8"), "L"))
    return _SPR[k]


def aurora(cv, t):
    """three slowly drifting colour blobs behind everything"""
    for (cx, cy, r, col, sp, ph) in ((560, 200, 300, CYAN, .45, 0), (120, 760, 380, VIOLET, .35, 2), (600, 1080, 300, PINK, .4, 4), (80, 150, 220, (60, 90, 255), .5, 1)):
        im, m = _blob(r, col)
        x = cx + 70 * math.sin(t * sp + ph)
        y = cy + 60 * math.cos(t * sp * 1.2 + ph)
        cv.im.paste(im, (int((x - r) * S), int((y - r) * S)), m)


def glass(cv, box, r=22, a=1.0, tint=None, edge=None):
    x0, y0, x1, y1 = box
    base = tint or (255, 255, 255)
    cv.rr(box, r, fill=base + (int(22 * a),), outline=(edge or (255, 255, 255)) + (int(60 * a),), w=1.4)
    cv.line([(x0 + r, y0 + 1.5), (x1 - r, y0 + 1.5)], (255, 255, 255, int(70 * a)), 1.2)


def pill(cv, cx, cy, s, size=16, fill=(255, 255, 255), fg=WHITE, a=1.0, solid=False):
    w = cv.tw(s, "lat", size) + 34
    h = size + 20
    if solid:
        cv.rr((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=fill + (int(255 * a),))
        cv.text(cx, cy, s, "lat", size, fg + (int(255 * a),), "mm")
    else:
        cv.rr((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), h / 2, fill=fill + (int(30 * a),), outline=fill + (int(150 * a),), w=1.4)
        cv.text(cx, cy, s, "lat", size, fg + (int(255 * a),), "mm")
    return w


def mini_post(cv, x, y, w, h, k, a=1.0):
    """tiny post thumbnail: gradient-ish block + glyph"""
    cols = [(CYAN, VIOLET), (VIOLET, PINK), (PINK, AMBER), (GREEN, CYAN)]
    c1, c2 = cols[k % 4]
    for i in range(6):
        cv.rr((x, y + h * i / 6, x + w, y + h * (i + 1) / 6 + 1), 6 if i in (0, 5) else 0, fill=mixc(c1, c2, i / 5) + (int(255 * a),))
    icon(cv, ("play", "bars", "star", "heart")[k % 4], x + w / 2, y + h / 2, min(w, h) * .22, (255, 255, 255, int(235 * a)))


# ------------------------------------------------------------------ scenes (graphics area y 100..860)
def hero(cv, t, tag, title, ic):
    a = pr(t, 0, .5)
    pill(cv, W / 2, 175, tag, 15, CYAN, CYAN, a)
    for k in range(5, 0, -1):
        cv.ell(W / 2, 390, 118 + k * 9, outline=CYAN + (int(22 * a / k),), w=2)
    cv.ell(W / 2, 390, 112 * a + 1, fill=(255, 255, 255, 20), outline=CYAN + (int(200 * a),), w=2.5)
    cv.ell(W / 2, 390, 78 * a + 1, fill=CYAN + (int(255 * a),))
    icon(cv, ic, W / 2, 390, 40 * a, INK)
    lines = title.upper().split(" ", 1) if len(title) > 14 and " " in title else [title.upper()]
    if len(lines) == 2 and len(lines[0]) < 5:
        lines = [title.upper()]
    for i, s in enumerate(lines):
        b = pr(t, .25 + i * .2, .75 + i * .2)
        size = 58 if max(len(x) for x in lines) <= 11 else 46
        cv.text(W / 2, 600 + i * 78 + (1 - b) * 40, s, "lat", size, (WHITE if i == 0 else CYAN) + (int(255 * b),), "mm")
    for i in range(3):
        cv.ell(W / 2 - 24 + i * 24, 760, 5, fill=(CYAN if i == 0 else (255, 255, 255, 70)))


def problem(cv, t, pains):
    a = pr(t, 0, .5)
    cv.ell(W / 2, 290, 100 * a + 1, fill=PINK + (40,), outline=PINK + (255,), w=4)
    cv.line([(W / 2 - 38, 252), (W / 2 + 38, 328)], PINK, 11)
    cv.line([(W / 2 + 38, 252), (W / 2 - 38, 328)], PINK, 11)
    pill(cv, W / 2, 440, "THE PROBLEM", 17, PINK, PINK, pr(t, .3, .7), solid=False)
    for i, p in enumerate(pains):
        b = pr(t, .6 + i * .3, 1.1 + i * .3)
        y = 520 + i * 92 + (1 - b) * 30
        glass(cv, (110, y, 610, y + 70), 35, b, PINK)
        cv.ell(150, y + 35, 17, fill=PINK + (int(255 * b),))
        cv.line([(144, y + 29), (156, y + 41)], INK, 3); cv.line([(156, y + 29), (144, y + 41)], INK, 3)
        cv.text(185, y + 35, p, "lat", 21, WHITE + (int(255 * b),), "lm")


def gets(cv, t, items):
    pill(cv, W / 2, 170, "WHAT YOU GET", 16, CYAN, CYAN, pr(t, 0, .4))
    for i, label in enumerate(items):
        a = pr(t, .3 + i * .5, .85 + i * .5)
        y = 250 + i * 190 + (1 - a) * 36
        glass(cv, (70, y, 650, y + 150), 28, a, CYAN)
        cv.ell(135, y + 75, 38, fill=CYAN + (int(255 * a),))
        icon(cv, "check", 135, y + 75, 22, INK)
        words = label.split()
        l1, l2 = (" ".join(words[:3]), " ".join(words[3:])) if len(words) > 3 else (label, "")
        cv.text(195, y + (58 if l2 else 75), l1, "lat", 24, WHITE + (int(255 * a),), "lm")
        if l2:
            cv.text(195, y + 96, l2, "latm", 22, MUTE + (int(255 * a),), "lm")


def steps(cv, t, items):
    pill(cv, W / 2, 160, "HOW IT WORKS", 16, VIOLET, WHITE, pr(t, 0, .4))
    cv.line([(150, 280), (150, 700)], (255, 255, 255, 50), 3)
    cv.line([(150, 280), (150, 280 + 420 * pr(t, .4, 2.4))], CYAN, 3)
    for i, (lab, _) in enumerate(items):
        a = pr(t, .4 + i * .6, .95 + i * .6)
        y = 240 + i * 215 + (1 - a) * 30
        glass(cv, (200, y, 660, y + 150), 26, a)
        cv.ell(150, y + 75, 38 * a + 1, fill=CYAN)
        cv.text(150, y + 75, str(i + 1), "lat", max(4, 34 * a), INK, "mm")
        cv.text(235, y + 75, lab, "lat", 26, WHITE + (int(255 * a),), "lm")


def example(cv, t, niche, before, after):
    pill(cv, W / 2, 160, "EXAMPLE · " + niche.upper(), 16, AMBER, INK, pr(t, 0, .4), solid=True)
    for i, (lab, txt, c) in enumerate((("BEFORE", before, PINK), ("AFTER", after, CYAN))):
        a = pr(t, .4 + i * .8, 1 + i * .8)
        y = 250 + i * 270 + (1 - a) * 36
        glass(cv, (60, y, 660, y + 220), 30, a, c, c)
        cv.text(95, y + 38, lab, "lat", 18, c + (int(255 * a),))
        words = txt.split()
        mid = (len(words) + 1) // 2 if len(txt) > 26 else len(words)
        for j, ln in enumerate((" ".join(words[:mid]), " ".join(words[mid:]))):
            if ln:
                cv.text(W / 2, y + (118 if mid == len(words) else 100) + j * 46, ln, "lat", 29, WHITE + (int(255 * a),), "mm")
    cv.text(W / 2, 825, "ILLUSTRATIVE EXAMPLE", "lat", 12, MUTE, "mm")


def calendar(cv, t):
    pill(cv, W / 2, 130, "30-DAY CONTENT PLAN", 15, CYAN, CYAN)
    for i, d in enumerate("MTWTFSS"):
        cv.text(63 + i * 86 + 39, 190, d, "lat", 13, MUTE, "mm")
    n = 0
    for r in range(5):
        for c in range(7):
            n += 1
            if n > 30:
                break
            x, y = 63 + c * 86, 215 + r * 86
            a = pr(t, .3 + (r * 7 + c) * .07, .55 + (r * 7 + c) * .07)
            glass(cv, (x, y, x + 78, y + 78), 14, 1)
            cv.text(x + 8, y + 7, str(n), "latm", 10, MUTE)
            if a > 0:
                mini_post(cv, x + 12, y + 22 + (1 - a) * 8, 54, 48, (r + c), a)
    cnt = int(30 * pr(t, .3, 2.8))
    pill(cv, W / 2, 700, f"{cnt} POSTS PLANNED", 22, CYAN, INK, 1, solid=True)
    pill(cv, W / 2, 770, "REELS · CAROUSELS · POSTERS", 13, WHITE, WHITE, .8)


def feedphone(cv, t, label="POSTED"):
    box = ui.phone(cv, 190, 105, 340, 740, 1, dark=True)
    x0, y0, x1, y1 = box
    for i in range(5):
        cv.ell(x0 + 34 + i * 62, y0 + 34, 22, outline=(CYAN, VIOLET, PINK, AMBER, GREEN)[i], w=2.5)
        cv.ell(x0 + 34 + i * 62, y0 + 34, 17, fill=(40, 48, 100))
    times = ["09:00 AM", "01:00 PM", "06:30 PM"]
    for i in range(3):
        a = pr(t, .3 + i * .9, .9 + i * .9)
        if a <= 0:
            continue
        y = y0 + 80 + i * 224 + (1 - a) * 60
        cv.rr((x0 + 12 + (1 - a) * 80, y, x1 - 12 + (1 - a) * 80, y + 208), 14, fill=(30, 38, 88, int(255 * a)))
        mini_post(cv, x0 + 24 + (1 - a) * 80, y + 12, (x1 - x0) - 48, 112, i, a)
        cv.rr((x0 + 24, y + 136, x0 + 150, y + 146), 5, fill=(255, 255, 255, int(90 * a)))
        cv.rr((x0 + 24, y + 156, x0 + 100, y + 164), 4, fill=(255, 255, 255, int(50 * a)))
        b = pr(t, .8 + i * .9, 1.2 + i * .9)
        if b > 0:
            pill(cv, x1 - 92, y + 178, f"{label} · {times[i]}", 10, GREEN, INK, b, solid=True)


def reelmaker(cv, t):
    x, y, w, h = 210, 120, 300, 520
    cv.rr((x - 6, y - 6, x + w + 6, y + h + 6), 36, fill=(14, 18, 48), outline=CYAN + (200,), w=2.5)
    for i in range(10):
        cv.rr((x, y + h * i / 10, x + w, y + h * (i + 1) / 10 + 1), 30 if i in (0, 9) else 0, fill=mixc(VIOLET, PINK, i / 9))
    pulse = 1 + .08 * math.sin(t * 5)
    cv.ell(x + w / 2, y + 190, 50 * pulse, fill=(255, 255, 255, 60))
    icon(cv, "play", x + w / 2, y + 190, 28, WHITE)
    words = "NEW IDEA IN 30 SECONDS".split()
    for i, wd in enumerate(words):
        a = pr(t, .5 + i * .25, .8 + i * .25)
        cv.text(x + w / 2, y + 296 + i * 34, wd, "lat", 26, WHITE + (int(255 * a),), "mm")
    for i in range(28):
        hh = 8 + 26 * abs(math.sin(t * 6 + i * .7)) * (.4 + .6 * math.sin(i / 27 * math.pi))
        cv.rr((x + 20 + i * 9.2, y + h - 30 - hh / 2, x + 26 + i * 9.2, y + h - 30 + hh / 2), 3, fill=(255, 255, 255, 220))
    cv.rr((x + 20, y + h - 12, x + 20 + (w - 40) * ((t * .3) % 1), y + h - 8), 2, fill=CYAN)
    for i, (ic, s) in enumerate((("chat", "VOICEOVER"), ("bolt", "MUSIC"), ("star", "GRAPHICS"), ("eye", "SUBTITLES"))):
        a = pr(t, 1 + i * .3, 1.5 + i * .3)
        cx, cy = 195 + (i % 2) * 330, 725 + (i // 2) * 80
        glass(cv, (cx - 130, cy - 30, cx + 130, cy + 30), 30, a)
        icon(cv, ic, cx - 95, cy, 13, CYAN)
        cv.text(cx - 65, cy, s, "lat", 16, WHITE + (int(255 * a),), "lm")


def slides(cv, t, label="SWIPE", company=False):
    pos = min(2.0, max(0.0, (t - .3) * 1.1))
    pos = int(pos) + ease(pos - int(pos)) if pos < 2 else 2
    top = 200 if company else 160
    if company:
        glass(cv, (70, 120, 650, 190), 20)
        cv.ell(112, 155, 24, fill=VIOLET)
        cv.text(112, 155, "in", "lat", 18, WHITE, "mm")
        cv.text(150, 143, "Your Company Page", "lat", 17, WHITE, "lm")
        cv.text(150, 168, "Document post · PDF carousel", "latm", 12, MUTE, "lm")
    order = sorted(range(3), key=lambda i: -abs(i - pos))
    for i in order:
        d = i - pos
        cx = 360 + d * 300
        sc = 1 - .12 * min(1, abs(d))
        w, h = 330 * sc, 420 * sc
        yy = top + 20 + (1 - sc) * 100
        al = 1 - .45 * min(1, abs(d))
        cv.rr((cx - w / 2, yy, cx + w / 2, yy + h), 26, fill=mixc(CARD2, (60, 50, 140), .5) + (int(255 * al),), outline=(CYAN if i == round(pos) else LINE) + (int(255 * al),), w=2)
        ic = ("target", "bolt", "star")[i]
        cv.ell(cx, yy + 120 * sc, 46 * sc, fill=(CYAN, VIOLET, PINK)[i] + (int(255 * al),))
        icon(cv, ic, cx, yy + 120 * sc, 24 * sc, INK)
        cv.rr((cx - 90 * sc, yy + 210 * sc, cx + 90 * sc, yy + 224 * sc), 7, fill=(255, 255, 255, int(200 * al)))
        cv.rr((cx - 70 * sc, yy + 244 * sc, cx + 70 * sc, yy + 256 * sc), 6, fill=(255, 255, 255, int(100 * al)))
        cv.rr((cx - 80 * sc, yy + 276 * sc, cx + 80 * sc, yy + 288 * sc), 6, fill=(255, 255, 255, int(100 * al)))
        cv.text(cx + w / 2 - 20, yy + 18, f"{i + 1}/3", "lat", 12, (255, 255, 255, int(200 * al)), "ra")
    for i in range(3):
        cv.ell(335 + i * 25, top + 480, 5, fill=CYAN if round(pos) == i else (255, 255, 255, 70))
    pill(cv, W / 2, top + 560, label, 16, CYAN, CYAN, 1)


def _bubble(cv, x, y, text, me, a):
    w = cv.tw(text, "lat", 20) + 40
    xx = x if not me else x - w
    cv.rr((xx, y, xx + w, y + 54), 27, fill=(CYAN + (int(255 * a),)) if me else (255, 255, 255, int(40 * a)), outline=None if me else (255, 255, 255, int(70 * a)), w=1.2)
    cv.text(xx + 20, y + 27, text, "lat", 20, (INK if me else WHITE) + (int(255 * a),), "lm")


def chat(cv, t):
    glass(cv, (50, 130, 670, 790), 34)
    cv.ell(100, 180, 22, fill=VIOLET)
    cv.text(100, 180, "B", "lat", 20, WHITE, "mm")
    cv.text(135, 172, "your_business", "lat", 16, WHITE, "lm")
    cv.text(135, 194, "Auto-reply ON", "latm", 12, GREEN, "lm")
    cv.line([(70, 218), (650, 218)], (255, 255, 255, 40), 1)
    msgs = [("Price kya hai?", False, .3), ("Hello! Packages ki details yahan hain.", True, 1.7), ("Booking karni hai", False, 2.8), ("Done! Aapka slot book ho gaya.", True, 4.1)]
    ys = [245, 325, 415, 495]
    for (s, me, t0), y in zip(msgs, ys):
        if me and t0 - .8 < t < t0:
            for k in range(3):
                cv.ell(560 + k * 20, y + 27, 5 + 2 * abs(math.sin(t * 8 + k)), fill=CYAN) if t < t0 else None
        a = pr(t, t0, t0 + .35)
        if a > 0:
            _bubble(cv, 80 if not me else 640, y + (1 - a) * 18, s, me, a)
    b = pr(t, 4.5, 5.0)
    if b > 0:
        glass(cv, (110, 600 + (1 - b) * 20, 610, 740 + (1 - b) * 20), 26, b, GREEN, GREEN)
        cv.ell(165, 670 + (1 - b) * 20, 28, fill=GREEN + (int(255 * b),))
        icon(cv, "check", 165, 670 + (1 - b) * 20, 15, INK)
        cv.text(215, 655 + (1 - b) * 20, "LEAD SAVED", "lat", 22, WHITE + (int(255 * b),), "lm")
        cv.text(215, 690 + (1 - b) * 20, "Name · Need · Contact", "latm", 15, MUTE + (int(255 * b),), "lm")


def report(cv, t):
    glass(cv, (50, 140, 670, 560), 32)
    cv.text(80, 175, "WEEKLY REPORT", "lat", 18, WHITE, "lm")
    pill(cv, 590, 175, "SAMPLE DATA", 11, AMBER, AMBER)
    vals = [.25, .3, .28, .45, .5, .62, .78]
    pts = [(90 + i * 90, 520 - 280 * v) for i, v in enumerate(vals)]
    p = pr(t, .3, 2.2) * (len(pts) - 1)
    drawn = [pts[0]]
    for i in range(1, len(pts)):
        if p >= i:
            drawn.append(pts[i])
        elif p > i - 1:
            f = p - (i - 1)
            drawn.append((lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f)))
    for y in (300, 400, 500):
        cv.line([(80, y), (640, y)], (255, 255, 255, 30), 1)
    if len(drawn) > 1:
        cv.line(drawn, CYAN, 5)
        cv.ell(drawn[-1][0], drawn[-1][1], 9, fill=WHITE, outline=CYAN, w=3)
    for i, (lab, val, c) in enumerate((("REACH", "12.4K", CYAN), ("SAVES", "320", VIOLET), ("DMs", "48", PINK))):
        a = pr(t, 1.8 + i * .3, 2.3 + i * .3)
        x = 50 + i * 210
        glass(cv, (x, 600 + (1 - a) * 20, x + 200, 760 + (1 - a) * 20), 26, a, c, c)
        cv.text(x + 100, 650 + (1 - a) * 20, val, "lat", 40, WHITE + (int(255 * a),), "mm")
        cv.text(x + 100, 710 + (1 - a) * 20, lab, "lat", 15, c + (int(255 * a),), "mm")


def brandkit(cv, t):
    glass(cv, (50, 140, 670, 800), 34)
    a = pr(t, 0, .5)
    cv.ell(135, 230, 46 * a + 1, fill=CYAN)
    cv.text(135, 230, "B", "lat", max(4, 46 * a), INK, "mm")
    cv.text(205, 215, "YOUR BRAND", "lat", 24, WHITE + (int(255 * a),), "lm")
    cv.text(205, 250, "Brand kit v1", "latm", 15, MUTE + (int(255 * a),), "lm")
    cv.text(80, 330, "COLOURS", "lat", 13, MUTE, "lm")
    for i, c in enumerate((CYAN, VIOLET, PINK, AMBER, (240, 240, 255))):
        b = pr(t, .5 + i * .2, .9 + i * .2)
        cv.ell(112 + i * 100, 400, 38 * b + 1, fill=c)
    cv.text(80, 500, "FONTS", "lat", 13, MUTE, "lm")
    b = pr(t, 1.6, 2.1)
    cv.text(110, 580, "Aa", "lat", 80 * b + 4, WHITE + (int(255 * b),), "lm")
    cv.text(300, 560, "Poppins Bold", "lat", 20, CYAN + (int(255 * b),), "lm")
    cv.text(300, 600, "Poppins Medium", "latm", 20, WHITE + (int(255 * b),), "lm")
    c = pr(t, 2.3, 2.8)
    cv.text(80, 680, "VOICE", "lat", 13, MUTE, "lm")
    for i, s in enumerate(("Friendly", "Clear", "Confident")):
        pill(cv, 160 + i * 150, 735, s, 15, CYAN, WHITE, c)


def offers(cv, t):
    a = pr(t, 0, .6)
    glass(cv, (80, 140 + (1 - a) * 40, 640, 760 + (1 - a) * 40), 36, a, AMBER, AMBER)
    pill(cv, W / 2, 210, "FESTIVE OFFER", 16, AMBER, INK, pr(t, .3, .7), solid=True)
    b = pr(t, .6, 1.2)
    cv.text(W / 2, 400, "20% OFF", "lat", 96 * b + 4, WHITE + (int(255 * b),), "mm")
    c = pr(t, 1.2, 1.7)
    cv.text(W / 2, 510, "Till 30th only", "lat", 28, AMBER + (int(255 * c),), "mm")
    d = pr(t, 1.7, 2.2)
    icon(cv, "cal", W / 2 - 150, 600, 20, WHITE + (int(255 * d),)) if False else None
    pill(cv, W / 2, 620, "DM  JOIN", 24, CYAN, INK, d, solid=True)
    pill(cv, W / 2, 700, "ONE OFFER · ONE DEADLINE · ONE ACTION", 11, WHITE, WHITE, d)


def approval(cv, t):
    glass(cv, (70, 140, 650, 640), 34)
    st = "DRAFT" if t < 2.2 else ("APPROVED" if t < 3.2 else "SCHEDULED 06:30 PM")
    col = AMBER if t < 2.2 else GREEN
    pill(cv, 190 if st == "DRAFT" else 230, 190, st, 14, col, INK, 1, solid=True)
    mini_post(cv, 100, 235, 520, 200, 1)
    cv.rr((100, 460, 400, 474), 7, fill=(255, 255, 255, 190))
    cv.rr((100, 490, 330, 502), 6, fill=(255, 255, 255, 100))
    cv.rr((100, 520, 360, 532), 6, fill=(255, 255, 255, 100))
    k = pr(t, 1.4, 2.2)
    cv.rr((100, 565, 330, 615), 25, fill=mixc((255, 255, 255), GREEN, k) + (int(60 + 195 * k),), outline=GREEN + (255,), w=2)
    cv.text(215, 590, "Approve", "lat", 20, INK if k > .5 else WHITE, "mm")
    cv.rr((350, 565, 600, 615), 25, outline=(255, 255, 255, 120), w=2)
    cv.text(475, 590, "Edit", "lat", 20, WHITE, "mm")
    if k > .6:
        cv.ell(215, 700, 34 * pr(t, 2.2, 2.7) + 1, fill=GREEN)
        icon(cv, "check", 215, 700, 20 * pr(t, 2.2, 2.7), INK)
        cv.text(270, 700, "You stay in control", "lat", 22, WHITE, "lm")


def reviews(cv, t):
    glass(cv, (60, 150, 660, 430), 32)
    for i in range(5):
        a = pr(t, .3 + i * .2, .6 + i * .2)
        icon(cv, "star", 190 + i * 85, 215, 30 * a + 1, AMBER)
    for i, w in enumerate((460, 400, 300)):
        cv.rr((100, 290 + i * 38, 100 + w * pr(t, 1, 1.8), 304 + i * 38), 7, fill=(255, 255, 255, 110))
    cv.text(W / 2, 400, "YOUR REAL CUSTOMER REVIEW", "lat", 12, MUTE, "mm")
    b = pr(t, 1.9, 2.6)
    cv.line([(W / 2, 450), (W / 2, 450 + 70 * b)], CYAN, 4)
    cv.poly([(W / 2 - 12, 520), (W / 2 + 12, 520), (W / 2, 540)], CYAN + (int(255 * b),)) if b > .9 else None
    c = pr(t, 2.5, 3.2)
    glass(cv, (60 + (1 - c) * 60, 560, 660 + (1 - c) * 60, 800), 32, c, CYAN, CYAN)
    pill(cv, W / 2, 610, "READY-TO-POST DESIGN", 14, CYAN, INK, c, solid=True)
    for i in range(5):
        icon(cv, "star", 215 + i * 72, 690, 22, AMBER + (int(255 * c),) if False else AMBER)
    cv.text(W / 2, 755, "Customer words, brand design", "latm", 18, WHITE + (int(255 * c),), "mm")


def platforms(cv, t):
    a = pr(t, 0, .5)
    cv.ell(W / 2, 330, 100 * a + 1, fill=(255, 255, 255, 25), outline=CYAN + (200,), w=2.5)
    cv.text(W / 2, 330, "ONE\nPLAN".replace("\n", " "), "lat", 22 * a + 2, WHITE, "mm")
    for i, (lab, c, ic, dx) in enumerate((("INSTAGRAM", PINK, "play", -150), ("LINKEDIN", VIOLET, "user", 150))):
        b = pr(t, .5 + i * .5, 1 + i * .5)
        tx, ty = W / 2 + dx, 620
        cv.line([(W / 2 + dx * .4, 420), (tx, ty - 60)], c + (120,), 3)
        k = (t * .8 + i * .4) % 1
        cv.ell(lerp(W / 2 + dx * .4, tx, k), lerp(420, ty - 60, k), 8, fill=c)
        cv.ell(tx, ty, 56 * b + 1, fill=c)
        icon(cv, ic, tx, ty, 28 * b, WHITE)
        pill(cv, tx, ty + 100, lab, 15, c, WHITE, b)
    pill(cv, W / 2, 790, "ONE PLAN · TWO PLATFORMS", 13, CYAN, CYAN, pr(t, 1.8, 2.3))


def workflow(cv, t):
    labs = (("Brief", "chat"), ("Brand kit", "star"), ("Content plan", "cal"), ("Auto-post", "bolt"), ("Weekly report", "bars"))
    cv.line([(150, 190), (150, 790)], (255, 255, 255, 40), 3)
    prog = pr(t, .3, 4.2)
    cv.line([(150, 190), (150, 190 + 600 * prog)], CYAN, 3)
    cv.ell(150, 190 + 600 * prog, 9, fill=WHITE)
    for i, (s, ic) in enumerate(labs):
        a = pr(t, .2 + i * .6, .7 + i * .6)
        y = 160 + i * 150 + (1 - a) * 24
        glass(cv, (200, y, 660, y + 100), 28, a, CYAN if prog * 4 >= i - .2 else None)
        cv.ell(150, y + 50, 30 * a + 1, fill=CYAN if prog * 4 >= i - .2 else (60, 70, 130))
        icon(cv, ic, 150, y + 50, 15 * a, INK)
        cv.text(240, y + 50, s, "lat", 26, WHITE + (int(255 * a),), "lm")
        cv.text(630, y + 50, f"0{i + 1}", "lat", 18, MUTE + (int(255 * a),), "rm")


def who(cv, t):
    pill(cv, W / 2, 170, "BUILT FOR LOCAL BRANDS", 15, CYAN, CYAN)
    items = ["Cafes", "Salons", "Clinics", "Gyms", "Coaching Classes", "Boutiques", "Real Estate", "Restaurants", "D2C Brands"]
    rows = [[0, 1, 2], [3, 4], [5, 6], [7, 8]]
    k = 0
    for r, row in enumerate(rows):
        ws = [cv.tw(items[i], "lat", 24) + 60 for i in row]
        x = W / 2 - (sum(ws) + 20 * (len(ws) - 1)) / 2
        for i, w in zip(row, ws):
            a = pr(t, .3 + k * .25, .7 + k * .25)
            k += 1
            c = (CYAN, VIOLET, PINK)[i % 3]
            y = 290 + r * 125
            cv.rr((x, y - 36 * a, x + w, y + 36 * a), 36 * a + 1, fill=c + (int(40 * a),), outline=c + (int(220 * a),), w=2)
            cv.text(x + w / 2, y, items[i], "lat", 24, WHITE + (int(255 * a),), "mm")
            x += w + 20


def profile_scene(cv, t):
    box = ui.phone(cv, 190, 105, 340, 740, 1)
    ui.profile(cv, box, t, "clean", (.2, .8, 1.5, 2.2, 2.9))
