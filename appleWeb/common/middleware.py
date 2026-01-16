from django.conf import settings
from django.http import HttpResponsePermanentRedirect


def _normalize_host(host):
    return host.split(":")[0].lower()


class DomainRedirectMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.redirect_host = getattr(settings, "REDIRECT_HOST", "").strip().lower()
        self.redirect_scheme = getattr(settings, "REDIRECT_SCHEME", "").strip().lower()

    def __call__(self, request):
        if self.redirect_host:
            request_host = _normalize_host(request.get_host())
            if request_host and request_host != self.redirect_host:
                scheme = self.redirect_scheme or request.scheme
                new_url = f"{scheme}://{self.redirect_host}{request.get_full_path()}"
                return HttpResponsePermanentRedirect(new_url)
        return self.get_response(request)
