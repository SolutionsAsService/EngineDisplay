"""Render every page with Django and write a plain static site to site/.

    python manage.py freeze

Writes site/<page>/index.html, copies the static files to site/assets/ and the GLB/STEP/JSON files to site/models/,
and writes the Shadw and Vercel files (vercel.json twice, fluid.json, root redirect, .vercelignore).
"""
import json
import shutil

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from django.test import Client
from django.urls import reverse


class Command(BaseCommand):
    help = "Freeze the Django site into static files in site/"

    def handle(self, *args, **opts):
        out = settings.FREEZE_DIR
        base = settings.BASE_DIR
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir(parents=True)
        call_command("collectstatic", interactive=False, verbosity=0)
        (out / "models").mkdir()
        for f in settings.MODELS_DIR.iterdir():
            if f.suffix in {".glb", ".step", ".json"}:
                shutil.copy(f, out / "models" / f.name)
        client = Client(HTTP_HOST="localhost")
        written = []
        for name in ["home", "car", "diesel", "aircraft", "about"]:
            url = reverse(name)
            r = client.get(url)
            if r.status_code != 200:
                raise CommandError(f"{url} returned {r.status_code}")
            dest = out / "index.html" if url == "/" else out / url.strip("/") / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(r.content)
            written.append(url)
        r = client.get("/this-page-does-not-exist")
        (out / "404.html").write_text(NOT_FOUND)

        common = {"framework": None, "installCommand": "", "buildCommand": "", "cleanUrls": True, "fluid": True}
        redirects = [{"source": f"/{p}.html", "destination": f"/{p}", "permanent": True} for p in ("car", "diesel", "aircraft", "about")]
        redirects.append({"source": "/index.html", "destination": "/", "permanent": True})
        (base / "vercel.json").write_text(json.dumps({**common, "outputDirectory": "site", "redirects": redirects}, indent=2) + "\n")
        (out / "vercel.json").write_text(json.dumps({**common, "outputDirectory": ".", "redirects": redirects}, indent=2) + "\n")
        (base / "fluid.json").write_text(json.dumps({"project": "enginedisplay", "static_dir": "site", "routes": [{"pattern": "/", "target": "static"}]}, indent=2) + "\n")
        (base / "index.html").write_text('<!DOCTYPE html>\n<meta charset="utf-8"><title>EngineDisplay</title>\n<meta http-equiv="refresh" content="0; url=site/">\n<link rel="canonical" href="https://enginedisplay.shadw.app/">\n<p><a href="site/">EngineDisplay</a></p>\n')
        (base / ".vercelignore").write_text("\n".join(["/cad/", "/config/", "/engines/", "/docs/", "/models/", "/tools/", "/venv/", "/manage.py", "/requirements.txt", ""]))
        self.stdout.write(f"froze {', '.join(written)} + 404 to site/ with assets, models, vercel.json, fluid.json")


NOT_FOUND = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Not found · EngineDisplay</title><link rel="stylesheet" href="/assets/engines/css/site.css"></head>
<body><main id="main"><section class="first"><div class="wrap"><h2>That page is not here</h2><p class="lede">Try the <a href="/">three engines</a>.</p></div></section></main></body></html>
"""
