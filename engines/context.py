from django.conf import settings


def site(request):
    return {"origin": settings.SITE_ORIGIN, "root": "/"}
