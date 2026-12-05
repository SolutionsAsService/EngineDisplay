from django.http import Http404
from django.shortcuts import render

from . import data


def _ctx(request, **kw):
    return {"engines": data.engines(), "freecad": data.freecad(), **kw}


def home(request):
    return render(request, "engines/home.html", _ctx(request, totals=data.totals(), page="home"))


def engine(request, eid):
    e = data.by_id(eid)
    if e is None:
        raise Http404("No such engine")
    others = [o for o in data.engines() if o["id"] != eid]
    return render(request, "engines/engine.html", _ctx(request, e=e, others=others, page=eid))


def about(request):
    return render(request, "engines/about.html", _ctx(request, page="about"))
