from django.utils.deprecation import MiddlewareMixin
from .auth import AuthService

class SessionMiddleware(MiddlewareMixin):
    def process_request(self, request):
        token = request.COOKIES.get("session_token")
        if token:
            user = AuthService.validate_session_token(token)  
            request.user = user  
        else:
            request.user = None
