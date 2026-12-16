"""Eye check: SET=city_street python bounce/run.py bounce/scenes/eyetest.py ... -> 6 stills of the Sky Eye."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "tools")]
import anim, shots as C, powers  # noqa

def build():
    S = anim.Scene("eyetest", duration=6 / 24, set_name=os.environ.get("SET", "city_street"))
    S.look = os.environ.get("LOOK", "eclipse")
    leo = S.actor("leo", avatar="leo", x=0.0, y=0.0, yaw=0)
    lily = S.actor("lily", avatar="lily_s", x=2.5, y=0.5, yaw=-30)
    E = [0, -150, 260]
    f = 1 / 24
    powers.add_glow(S, {"shape": "eye", "pos": E, "R": 34, "color": "#ff9a1a",
                        "keys": [[0.0, 0.0, 0, 0, 0], [f, 0.5, 0, 0, 0], [2 * f, 1.0, -60, 0, 0],
                                 [3 * f, 1.0, 0, 0, 0], [4 * f, 1.0, 40, 0, 0], [5 * f, 0.1, 0, 0, 0]]},
                    lambda t: t)
    cams = [([0, 20, 3], E, 50), ([0, 20, 3], E, 18), ([0, 20, 3], E, 18),
            ([4, 10, 1.5], [0, 0, 5], 60), ([0, 20, 3], E, 18), ([0, -40, 150], E, 60)]
    import math
    for i, (fr, tg, fov) in enumerate(cams):
        dv = [fr[k] - tg[k] for k in range(3)]
        dist = math.sqrt(sum(x * x for x in dv))
        v = dict(tx=tg[0], ty=tg[1], tz=tg[2], dist=dist, az=math.degrees(math.atan2(-dv[0], dv[1])),
                 el=math.degrees(math.asin(dv[2] / dist)), fov=fov, roll=0.0, sx=0.0, sy=0.0)
        C._cut(S, i / 24, v, [], "shot", "hold", 0.0)
    return S
