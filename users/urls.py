from django.urls import path
from .views import registration, login, logout, request_password_reset, reset_password_view

urlpatterns = [
    path('registration/',registration, name='registration'),
    path('', login, name='login'),
    path('logout/', logout, name='logout'),
    path("forgot-password/", request_password_reset, name="forgot_password"),
    path("reset-password/<str:token>/", reset_password_view, name="reset_password"),
]