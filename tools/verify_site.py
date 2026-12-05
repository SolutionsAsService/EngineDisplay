"""Check the frozen site: Shadw/Vercel files agree, og:image is absolute, internal links and assets resolve.

    python manage.py freeze && python tools/verify_site.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
errs = []
need = lambda ok, msg: ok or errs.append(msg)
root, inner, fluid = (json.loads((ROOT / p).read_text()) for p in ("vercel.json", "site/vercel.json", "fluid.json"))
need(root["framework"] is None and root["installCommand"] == "" and root["buildCommand"] == "", "root vercel.json has a build step")
need(root["outputDirectory"] == "site" and inner["outputDirectory"] == ".", "outputDirectory mismatch")
need(root["cleanUrls"] and root["fluid"] and inner["cleanUrls"] and inner["fluid"], "cleanUrls/fluid must be true")
need(fluid == {"project": "enginedisplay", "static_dir": "site", "routes": [{"pattern": "/", "target": "static"}]}, "fluid.json shape")
need("url=site/" in (ROOT / "index.html").read_text(), "root redirect missing")
for line in filter(None, (ROOT / ".vercelignore").read_text().splitlines()):
    need(line.startswith("/"), f".vercelignore not root-anchored: {line}")


def exists(u):
    p = SITE / u.lstrip("/")
    return p.is_file() or (p / "index.html").is_file()


pages = list(SITE.rglob("*.html"))
for f in pages:
    h = f.read_text()
    rel = f.relative_to(SITE)
    og = re.search(r'property="og:image" content="([^"]+)"', h)
    need(not og or og.group(1).startswith("https://enginedisplay.shadw.app/"), f"{rel}: og:image not absolute")
    for m in re.finditer(r'(?:href|src)="(/[^"#?]*)', h):
        need(exists(m.group(1)), f"{rel}: dead link {m.group(1)}")
for e in json.loads((ROOT / "models" / "engines.json").read_text())["engines"]:
    need(f"{e['displacement_cc']:,} cc" in (SITE / e["id"] / "index.html").read_text(), f"{e['id']}: displacement not printed")
print("\n".join("FAIL " + e for e in errs) or f"ok: {len(pages)} pages, config agrees, links resolve, figures match models/engines.json")
sys.exit(1 if errs else 0)
