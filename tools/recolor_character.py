"""Make a new character by recolouring a bundled one (no Roblox install needed).

    python tools/recolor_character.py leo --like red --hue 0.62 --sat 0.8 --val 0.7 --role "Leo" [--acc-hue 0.62] [--height 0.9]

Copies assets/avatars_classic/<like>/ to <name>/, shifts the hue of every clothing pixel of body.png (skin-coloured
pixels are kept), optionally recolours the accessories (hair/hats) too, and writes avatars_classic/<name>.json.
"""
import argparse, colorsys, json, os, shutil
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def shift(img, hue, sat, val, keep=None, tol=40.0):
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    rgb = a[..., :3]
    mx, mn = rgb.max(-1), rgb.min(-1)
    d = mx - mn + 1e-6
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6.0
    s = np.where(mx > 0, d / (mx + 1e-6), 0)
    v = mx
    h2 = (h + hue) % 1.0
    s2 = np.clip(s * sat, 0, 1)
    v2 = np.clip(v * val, 0, 1)
    i = np.floor(h2 * 6).astype(int) % 6
    f = h2 * 6 - np.floor(h2 * 6)
    p, q, t = v2 * (1 - s2), v2 * (1 - f * s2), v2 * (1 - (1 - f) * s2)
    out = np.stack([np.choose(i, [v2, q, p, p, t, v2]), np.choose(i, [t, v2, v2, q, p, p]),
                    np.choose(i, [p, p, t, v2, v2, q])], -1)
    if keep is not None:                                    # keep skin-coloured pixels as they are
        k = np.array([int(keep[j:j + 2], 16) for j in (1, 3, 5)], np.float32) / 255.0
        dist = np.sqrt(((rgb - k) ** 2).sum(-1)) * 255.0
        m = (dist < tol)[..., None]
        out = np.where(m, rgb, out)
    a[..., :3] = out
    return Image.fromarray((a * 255).astype(np.uint8), "RGBA")


ap = argparse.ArgumentParser()
ap.add_argument("name")
ap.add_argument("--like", required=True)
ap.add_argument("--hue", type=float, default=0.0)
ap.add_argument("--sat", type=float, default=1.0)
ap.add_argument("--val", type=float, default=1.0)
ap.add_argument("--acc-hue", type=float, default=None, help="also recolour hats/hair by this hue shift")
ap.add_argument("--acc-sat", type=float, default=1.0)
ap.add_argument("--acc-val", type=float, default=1.0)
ap.add_argument("--height", type=float, default=None)
ap.add_argument("--role", default="")
a = ap.parse_args()

src = os.path.join(ROOT, "assets", "avatars_classic", a.like)
dst = os.path.join(ROOT, "assets", "avatars_classic", a.name)
if os.path.isdir(dst):
    shutil.rmtree(dst)
shutil.copytree(src, dst)
rec = json.load(open(os.path.join(ROOT, "avatars_classic", a.like + ".json")))
skin = rec.get("body_colors", {}).get("torso")
if a.hue or a.sat != 1 or a.val != 1:
    shift(Image.open(os.path.join(dst, "body.png")), a.hue, a.sat, a.val, keep=skin).save(os.path.join(dst, "body.png"))
if a.acc_hue is not None:
    for f in os.listdir(dst):
        if f.startswith("acc_") and f.endswith(".png"):
            shift(Image.open(os.path.join(dst, f)), a.acc_hue, a.acc_sat, a.acc_val).save(os.path.join(dst, f))
av = json.load(open(os.path.join(dst, "avatar.json")))
av["name"] = a.name
if a.height:
    av["height"] = a.height
json.dump(av, open(os.path.join(dst, "avatar.json"), "w"))
rec["name"] = a.name
rec["role"] = a.role or ("recoloured " + a.like)
if a.height:
    rec["height"] = a.height
rec["recolor"] = {"like": a.like, "hue": a.hue, "sat": a.sat, "val": a.val, "acc_hue": a.acc_hue}
json.dump(rec, open(os.path.join(ROOT, "avatars_classic", a.name + ".json"), "w"), indent=2)
print("made", a.name, "from", a.like)
