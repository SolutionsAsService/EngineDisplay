"""One source of truth: models/engines.json, written by cad/build_engines.py. Every figure a page prints comes from it."""
import json
from functools import lru_cache

from django.conf import settings

ORDER = ["car", "diesel", "aircraft"]
NAV_LABEL = {"car": "Car", "diesel": "Truck", "aircraft": "Aircraft"}


@lru_cache(maxsize=1)
def load():
    with open(settings.MODELS_DIR / "engines.json") as f:
        return json.load(f)


def engines():
    by = {e["id"]: e for e in load()["engines"]}
    out = []
    for i in ORDER:
        e = dict(by[i])
        e["nav"] = NAV_LABEL[i]
        e["litres"] = round(e["displacement_cc"] / 1000, 1)
        e["rod_ratio_text"] = f"{e['rod_ratio']:.2f}"
        e["glb_mb"] = f"{e['glb_bytes'] / 1e6:.1f}"
        out.append(e)
    return out


def by_id(eid):
    return next((e for e in engines() if e["id"] == eid), None)


def totals():
    es = engines()
    return {"cc": sum(e["displacement_cc"] for e in es), "cylinders": sum(e["n"] for e in es), "parts": sum(e["parts"] for e in es)}


def freecad():
    return load()["freecad"]
