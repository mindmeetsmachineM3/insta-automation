import fx
import ui
from services import SERVICES
from ui import *

HANDLE = ""


def brand(cv, t, handle="", early=False):
    a = pr(t, .1, .7)
    for k in range(6, 0, -1):
        cv.rr((90 - k * 3, 250 - k * 3, 630 + k * 3, 640 + k * 3), 36 + k * 3, outline=CYAN + (int(20 * a / k),), w=2)
    fx.glass(cv, (90, 250, 630, 640), 36, a, CYAN, CYAN)
    cv.ell(W / 2, 340, 52 * a + 1, fill=CYAN)
    icon(cv, "bolt", W / 2, 340, 28 * a, INK)
    cv.text(W / 2, 430, "INSTA AUTOMATION AI", "lat", 30, WHITE + (int(255 * a),), "mm")
    cv.text(W / 2, 475, "Your content. On autopilot.", "latm", 19, MUTE + (int(255 * a),), "mm")
    b = pr(t, .8, 1.3)
    fx.pill(cv, W / 2, 545, "DM  " + ("EARLY" if early else "AUTOMATE"), 26, CYAN, INK, b, solid=True)
    if handle:
        cv.text(W / 2, 603, "@" + handle, "lat", 18, CYAN + (int(255 * b),), "mm")
    fx.pill(cv, W / 2, 710, "FOLLOW  ·  SAVE  ·  SHARE", 14, VIOLET, WHITE, pr(t, 1.2, 1.7))


def draw(cv, sc, t, dur):
    v, sv = sc["vis"], sc["svc"]
    idx = [s["id"] for s in SERVICES].index(sv["id"]) + 1
    if v == "hero":
        fx.hero(cv, t, f"SERVICE {idx:02d}", sv["title"], sv["icon"])
    elif v == "problem":
        fx.problem(cv, t, sv["pains"])
    elif v == "gets":
        fx.gets(cv, t, sv["gets"])
    elif v == "steps":
        fx.steps(cv, t, sv["steps"])
    elif v == "example":
        fx.example(cv, t, sc["niche"], sv["before"], sv["after"])
    elif v == "brand":
        brand(cv, t, HANDLE, bool(sv.get("cta")))
    elif v == "feedphone":
        fx.feedphone(cv, t)
    elif v == "reelmaker":
        fx.reelmaker(cv, t)
    elif v == "slides":
        fx.slides(cv, t, "SWIPE-WORTHY CAROUSELS")
    elif v == "linkedin":
        fx.slides(cv, t, "LINKEDIN DOCUMENT POST", company=True)
    elif v == "profile":
        fx.profile_scene(cv, t)
    elif v == "calendar":
        fx.calendar(cv, t)
    elif v == "chat":
        fx.chat(cv, t)
    elif v == "report":
        fx.report(cv, t)
    elif v == "brandkit":
        fx.brandkit(cv, t)
    elif v == "offers":
        fx.offers(cv, t)
    elif v == "approval":
        fx.approval(cv, t)
    elif v == "reviews":
        fx.reviews(cv, t)
    elif v == "platforms":
        fx.platforms(cv, t)
    elif v == "workflow":
        fx.workflow(cv, t)
    elif v == "who":
        fx.who(cv, t)
