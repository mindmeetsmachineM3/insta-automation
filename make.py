"""python make.py [--fake] [--service autopost] [--niche Cafe]  -> output/<id>.mp4 + .txt"""
import argparse
import os
import subprocess
from pathlib import Path

from PIL import Image

import fx
import music
import scenes
import services
import ui
import voice

FPS = 24
OUT = Path(__file__).parent / "output"


def render(v, fake, tmp):
    sc = v["scenes"]
    durs, vwav, vname = voice.build([s["say"] for s in sc], tmp, fake)
    total = sum(durs)
    bgm = tmp / "bgm.wav"
    music.track(total + 1, abs(hash(v["id"])) % 9999, str(bgm))
    mix = tmp / "mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vwav), "-i", str(bgm), "-filter_complex",
                    "[1:a]volume=0.14[b];[0:a][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[o]", "-map", "[o]", str(mix)], check=True)
    OUT.mkdir(exist_ok=True)
    out = OUT / f"{v['id']}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ui.W}x{ui.H}", "-r", str(FPS), "-i", "-",
                          "-i", str(mix), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                          "-shortest", str(out)], stdin=subprocess.PIPE)
    prev = None
    for k, s in enumerate(sc):
        d = durs[k]
        for f in range(int(d * FPS)):
            t = f / FPS
            gt = sum(durs[:k]) + t
            cv = ui.Cv()
            fx.aurora(cv, gt)
            ui.header(cv, v["tag"][:26], services.BRAND.upper())
            scenes.draw(cv, s, t, d)
            cv.rr((36, 884, 684, 1128), 30, fill=(8, 10, 34, 150), outline=(255, 255, 255, 40), w=1.2)
            ui.subtitle(cv, s["say"], t, d, y=910)
            cv.rr((34, 1236, ui.W - 34, 1241), 3, fill=(255, 255, 255, 40))
            cv.rr((34, 1236, 34 + (ui.W - 68) * gt / total, 1241), 3, fill=ui.CYAN)
            cv.text(ui.W / 2, 1262, services.BRAND, "latm", 11, ui.MUTE, "mm")
            im = cv.out()
            if prev is not None and f < 6:
                im = Image.blend(prev, im, (f + 1) / 7)
            prev = im
            p.stdin.write(im.tobytes())
    p.stdin.close()
    p.wait()
    (OUT / f"{v['id']}.txt").write_text(v["caption"] + "\n\n" + v["tags"] + "\n\nVoice: " + vname + "\n", encoding="utf-8")
    print("done", out, f"{total:.1f}s", vname)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--service")
    ap.add_argument("--niche", default="Cafe")
    a = ap.parse_args()
    scenes.HANDLE = os.getenv("IAA_HANDLE", "")
    for sv in services.SERVICES:
        if a.service and a.service != sv["id"]:
            continue
        v = services.video(sv, a.niche)
        render(v, a.fake, Path("/tmp/iaa_tmp") / v["id"])
