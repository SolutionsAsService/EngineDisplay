from django.conf import settings
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path("", include("engines.urls")),
    # The GLB, STEP and engines.json files; the freeze command copies this folder into site/models/.
    re_path(r"^models/(?P<path>.*)$", serve, {"document_root": settings.MODELS_DIR}),
]
