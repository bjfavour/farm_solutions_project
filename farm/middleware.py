# farm/middleware.py
from datetime import date
from django.http import JsonResponse

class SubscriptionCheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # allow admin and unauthenticated users
        if request.user.is_authenticated and not request.user.is_staff:
            sub = getattr(request.user, "subscription", None)
            if not sub or not sub.active or sub.expiry_date < date.today():
                # allow access to the subscription endpoints
                if request.path.startswith("/subscription"):
                    return self.get_response(request)
                return JsonResponse({"detail": "Subscription expired"}, status=403)

        return self.get_response(request)
