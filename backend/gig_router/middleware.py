from django.utils.deprecation import MiddlewareMixin


class CsrfExemptApiMiddleware(MiddlewareMixin):
    """
    Middleware that exempts API routes from CSRF protection
    """

    def process_view(self, request, view_func, view_args, view_kwargs):
        # Exempt API routes from CSRF
        if request.path.startswith('/api/'):
            setattr(request, '_dont_enforce_csrf_checks', True)

        return None

