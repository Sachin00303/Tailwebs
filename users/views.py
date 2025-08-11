from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from .models import SessionToken , User, PasswordResetToken
from .forms import RegistrationForm, LoginForm
from .auth import AuthService
from datetime import timedelta
import secrets
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from .forms import ForgotPasswordForm, ResetPasswordForm


@csrf_protect
def registration(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username', '').lower()
            name = form.cleaned_data.get('name', '')
            password = form.cleaned_data.get('password1')
            user = AuthService.register_user(username, name, password)
            if user:
                return render(request, "login.html", {"message": "Registration successful"})
            else:
                form.add_error('username', "This username is already taken.")
    else:
        form = RegistrationForm()

    return render(request, "registration.html", {"form": form})


@csrf_protect
def login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username', '')
            password = form.cleaned_data.get('password', '')

            user = AuthService.authenticate(username, password)

            if user:
                if not user.is_active:
                    return render(request, "login.html", {"message": "Your account is inactive."})
                token = AuthService.create_session_token(user)
                resp = redirect("students_list")
                resp.set_cookie(
                    key="session_token",
                    value=token,
                    httponly=True,
                    samesite="Strict")
                return resp
            else:
                return render(request, "login.html", {"message": "Invalid username or password"})
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})


@csrf_protect
def logout(request):
    token = request.COOKIES.get("session_token")
    if token:
        SessionToken.objects.filter(token=token).delete()
    resp = redirect("login")
    resp.delete_cookie("session_token")
    return resp

@csrf_protect
def request_password_reset(request):
    if request.method == "POST":
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]

            try:
                user = User.objects.get(username=email)
            except User.DoesNotExist:
                messages.info(request, "If an account with that email exists, you'll receive a reset link.")
                return redirect("forgot_password")
            token = secrets.token_hex(32)
            expires_at = timezone.now() + timedelta(hours=1)

            PasswordResetToken.objects.create(user=user, token=token, expires_at=expires_at)
            reset_path = reverse("reset_password", args=[token]) 
            reset_link = request.build_absolute_uri(reset_path)

            subject = "Password reset for your account"
            message = (
                f"Hi {user.name},\n\n"
                f"You (or someone pretending to be you) requested a password reset.\n\n"
                f"Click this link to reset your password (valid for 1 hour):\n\n{reset_link}\n\n"
                "If you didn't request this, you can safely ignore this email.\n"
            )
            from_email = getattr(settings, "EMAIL_HOST_USER")
            send_mail(subject, message, from_email, [email], fail_silently=False)

            messages.success(request, "If an account with that email exists, you'll receive a reset link.")
            return redirect("forgot_password")
    else:
        form = ForgotPasswordForm()

    return render(request, "forgot_password.html", {"form": form})


@csrf_protect
def reset_password_view(request, token):

    reset_token = get_object_or_404(PasswordResetToken, token=token)

    if reset_token.expires_at < timezone.now():
        reset_token.delete()
        messages.error(request, "This password reset link has expired.")
        return redirect("request_password_reset")

    if request.method == "POST":
        form = ResetPasswordForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data["password1"]
            user = reset_token.user
            user.password = make_password(new_password)
            user.save()
            reset_token.delete()

            messages.success(request, "Password reset successful. Please log in with your new password.")
            return redirect("login")
    else:
        form = ResetPasswordForm()

    return render(request, "reset_password.html", {"form": form, "token": token})
