from django.contrib.auth.hashers import make_password, check_password
from users.models import User ,SessionToken
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import redirect
from functools import wraps
import secrets
from datetime import timedelta
from django.utils import timezone


class AuthService:
    @staticmethod
    def register_user(username, name,password):
        if User.objects.filter(username=username).exists():
            return None
        hashed_password = make_password(password)
        user = User(username=username, name=name, password=hashed_password)
        user.save()
        return user

    @staticmethod
    def authenticate(username, password):
        try:
            user = User.objects.get(username=username)
        except ObjectDoesNotExist:
            return None

        if check_password(password, user.password):
            return user
        return None

    @staticmethod
    def create_session_token(user):
        token = secrets.token_urlsafe(32)
        SessionToken.objects.create(user=user,token=token,expires_at=timezone.now() + timedelta(hours=1))
        return token

    @staticmethod
    def validate_session_token(token):
        try:
            session = SessionToken.objects.get(token=token)
            if session.expires_at > timezone.now():
                return session.user
        except ObjectDoesNotExist:
            pass
        return None

def login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not getattr(request, 'user', None):
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper