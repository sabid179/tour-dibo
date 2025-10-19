from django.utils.deprecation import MiddlewareMixin
from django.contrib.messages import get_messages


class ClearMessagesMiddleware(MiddlewareMixin):
    def process_request(self, request):
        try:
            list(get_messages(request))
        except Exception:
            # If message storage not available, ignore silently
            pass
        return None
