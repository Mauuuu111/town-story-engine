"""belfry_live: the belfry (see belfry.py) without its fixed bell, for scenes where the bell moves.

Add the bell as a plan prop: {"prop": "big_bell", "pos": [0, -2, 17], "path": [[t, 0, -2, 0, 17, pitch], ...]}.
The prop's root is the axle (z 17); pitch swings it toward +y / -y. Its hammer (clapper) hangs inside to z ~7.4.
"""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location("setlib_belfry_base", os.path.join(os.path.dirname(__file__), "belfry.py"))
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)
HX, HY = _base.HX, _base.HY


def build(rng, lk):
    _base.build(rng, lk, bell=False)
