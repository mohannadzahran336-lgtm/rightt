from django.conf import settings
from django.contrib.auth import logout
from django.http import HttpResponseForbidden


class AdminSingleUserMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin/'):
            if request.user.is_authenticated:
                allowed_username = getattr(settings, 'ALLOWED_ADMIN_USERNAME', None)

                if allowed_username and request.user.username != allowed_username:
                    logout(request)
                    return HttpResponseForbidden('Forbidden')

                if not (request.user.is_staff or request.user.is_superuser):
                    logout(request)
                    return HttpResponseForbidden('Forbidden')

        return self.get_response(request)
