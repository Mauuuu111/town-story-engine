"""Make a character from parts of the bundled ones, without Roblox installed (new_character.py needs it).

    python tools/mix_character.py          builds the cast of "I Have To Tell My Dads"
mix(name, like, role, height, skin, shirt, pants, hair): shirt / pants = a character's name or your own 585x559
template .png; hair = [(character, accessory index), ...] ([] = bald).
"""
import json
import os
import shutil
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, R)
import build_avatar as BA  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

A, SP = os.path.join(R, "assets", "avatars_classic"), os.path.join(R, "avatars_classic")


def spec(n):
    return json.load(open(os.path.join(SP, n + ".json")))


def posmap(av, part, W, H):
    """texture pixel -> (x, y, z, normal) on that body part (nan where the part has no pixels)."""
    p = av["parts"][part]
    V, U, N = (np.array(p[k], float) for k in ("verts", "uvs", "normals"))
    out = np.full((H, W, 6), np.nan)
    for tri in p["faces"]:
        for k in range(1, len(tri) - 1):
            i = [tri[0], tri[k], tri[k + 1]]
            a, b, c = px = np.stack([U[i][:, 0] * W, U[i][:, 1] * H if FLIP else (1 - U[i][:, 1]) * H], 1)
            lo, hi = np.floor(px.min(0)).astype(int) - 2, np.ceil(px.max(0)).astype(int) + 2
            xs, ys = np.meshgrid(np.arange(max(lo[0], 0), min(hi[0], W)), np.arange(max(lo[1], 0), min(hi[1], H)))
            d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(d) < 1e-9:
                continue
            w0 = ((b[1] - c[1]) * (xs + .5 - c[0]) + (c[0] - b[0]) * (ys + .5 - c[1])) / d
            w1 = ((c[1] - a[1]) * (xs + .5 - c[0]) + (a[0] - c[0]) * (ys + .5 - c[1])) / d
            w2 = 1 - w0 - w1
            m = (w0 > -.04) & (w1 > -.04) & (w2 > -.04)
            P = w0[..., None] * V[i[0]] + w1[..., None] * V[i[1]] + w2[..., None] * V[i[2]]
            out[ys[m], xs[m]] = np.concatenate([P, np.broadcast_to(N[i[0]], P.shape)], -1)[m]
    return out


FLIP = True
FACES = {"Torso": (dict(F=231, R=165, L=361, B=427), 74, 2.0),
         "Right": (dict(L=19, B=85, R=151, F=217), 355, 1.0), "Left": (dict(F=308, L=374, B=440, R=506), 355, 1.0)}


def paint(im, av, part, tpl):
    """Draw a clothing template (585x559) on one body part of the 2048x1024 atlas `im` (float RGB)."""
    H, W = im.shape[:2]
    q = posmap(av, part, W, H)
    ok = ~np.isnan(q[..., 0])
    x, y, z, nx, ny, nz = [np.nan_to_num(q[..., k]) for k in range(6)]
    cols, y0, w = FACES[part.split()[0]]
    v = y0 + (1 - y) / 2 * 128
    for f, m, u, fw in (("F", nz < -.5, .5 - x / w, w), ("B", nz > .5, .5 + x / w, w), ("R", nx > .5, .5 - z, 1), ("L", nx < -.5, .5 + z, 1)):
        m = m & ok
        cx = np.clip(cols[f] + u * 64 * fw, cols[f], cols[f] + 64 * fw - 1).astype(int)
        cy = np.clip(v, y0, y0 + 127).astype(int)
        px = tpl[cy[m], cx[m]]
        al = px[:, 3:] / 255.0
        im[m] = im[m] * (1 - al) + px[:, :3] * al
    for m, yy in ((ny > .5, y0 + 1), (ny < -.5, y0 + 126)):       # top and bottom: the colour of that edge
        px = tpl[yy, cols["F"] + 16]
        if px[3] > 0:
            im[m & ok] = px[:3]


def dress(im, av, parts, ref, skin):
    if ref.endswith(".png"):
        t = np.asarray(Image.open(os.path.join(R, ref)).convert("RGBA")).astype(np.float32)
        for p in parts:
            paint(im, av, p, t)
        return ref
    donor = np.asarray(Image.open(os.path.join(A, ref, "body.png")).convert("RGB")).astype(np.float32)
    for p in parts:
        m = ~np.isnan(posmap(av, p, im.shape[1], im.shape[0])[..., 0])
        im[m] = donor[m]
    return spec(ref)["pants" if "Left Leg" in parts else "shirt"]


def mix(name, like, role, height, skin, shirt, pants, hair):
    out = os.path.join(A, name)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    base = json.load(open(os.path.join(A, like, "avatar.json")))
    s = spec(like)
    im = np.zeros((1024, 2048, 3), np.float32) + np.array(BA.hex_rgb(skin), np.float32) * 255
    if pants.endswith(".png"):
        dress(im, base, ["Torso"], pants, skin)
    pid = dress(im, base, ["Left Leg", "Right Leg"], pants, skin)
    sid = dress(im, base, ["Torso", "Left Arm", "Right Arm"], shirt, skin)
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).convert("RGBA").save(os.path.join(out, "body.png"))
    shutil.copy(os.path.join(A, like, "face.png"), out)
    base.update(name=name, height=height, accessories=[])
    base["parts"]["Head"]["color"] = list(BA.hex_rgb(skin))
    ids = []
    for who, i in hair:
        ac = json.load(open(os.path.join(A, who, "avatar.json")))["accessories"][i]
        base["accessories"].append(ac)
        ids.append(ac["id"])
        shutil.copy(os.path.join(A, who, ac["texture"]), out)
    json.dump(base, open(os.path.join(out, "avatar.json"), "w"))
    s.update(name=name, role=role, height=height, body_colors={k: skin for k in s["body_colors"]}, accessories=ids,
             shirt=sid, pants=pid)
    json.dump(s, open(os.path.join(SP, name + ".json"), "w"), indent=2)
    print("made", name)


if __name__ == "__main__":
    P = "assets/generated/clothes/"
    for n, (c, d) in enumerate((("#e5383b", "#b3282b"), ("#ff8c1a", "#cc6d10"), ("#f2c81a", "#c4a010"), ("#2fb344", "#23893a"),
                                ("#2f6fed", "#2455b8"), ("#8f3fd1", "#6f2fa5"))):
        t = Image.open(os.path.join(R, P, "max_tee.png")).convert("RGBA")      # the plain tee, dyed
        a = np.asarray(t).astype(np.float32).copy()
        lum = a[..., :3].mean(-1, keepdims=True) / 118.0
        a[..., :3] = np.clip(np.array(BA.hex_rgb(c)) * 255 * lum, 0, 255)
        Image.fromarray(a.astype(np.uint8)).save(os.path.join(R, P, "tee_%d.png" % n))
    for n, like, skin, sh, pants, hair in (("town_red", "gary", "#F5CDB0", 0, "dad", [("dad", 0)]),
                                           ("town_orange", "mom", "#8D5A3B", 1, "mom", [("lunchlady", 0)]),
                                           ("town_yellow", "pizza_guy", "#D9A27A", 2, "principal", [("pizza_guy", 1), ("dad_eli", 0)]),
                                           ("town_green", "mom", "#F5CDB0", 3, "dad", [("mom", 0)]),
                                           ("town_blue", "dad", "#8D5A3B", 4, "teacher", [("principal", 0), ("teacher", 1)]),
                                           ("town_purple", "doctor", "#E0AC86", 5, "mom", [("doctor", 0)])):
        mix(n, like, "a grown-up in town (rainbow tee)", 1.15, skin, P + "tee_%d.png" % sh, pants, hair)
    mix("max", "dad", "Max, 24, the only straight guy in town", 1.14, "#E0AC86", P + "max_tee.png", P + "cargo_shorts.png", [("dad_eli", 0)])
    mix("max_wet", "dad", "Max with coffee all over his shirt", 1.14, "#E0AC86", P + "max_tee_coffee.png", P + "cargo_shorts.png", [("dad_eli", 0)])
    mix("zoe_c", "mom", "Zoe, 24, the barista who just moved to town", 1.1, "#F5CDB0", P + "zoe_apron.png", "mom", [("tess", 0)])
    mix("chad", "dad", "Chad, 26. Everybody likes Chad", 1.28, "#D9A27A", P + "chad_tank.png", "dad", [("jax", 0)])
    mix("barb", "grandma", "Barb, 84. She will kick your ass", 1.08, "#F3D3BC", P + "barb_jacket.png", "principal", [("mrsclaus", 0), ("teacher", 1)])
    mix("dad_two", "pizza_guy", "Other Dad", 1.2, "#8D5A3B", "teacher", "principal", [("pizza_guy", 1), ("principal", 0)])
