from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
urlpatterns = [
#path("accounts/login/", views.user_login, name="Login"),
#path("accounts/logged_in/", views.logged_in, name="logged"),
#path("accounts/deactivated/", views.deactivated, name="deactivated"),
path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
path('password_change/',
auth_views.PasswordChangeView.as_view(),
name='password_change'),
path('password_change/done/',
auth_views.PasswordChangeDoneView.as_view(),
name='password_change_done'),
path('register/', views.register, name='register'),
path('account/edit/', views.edit, name='edit'),
path('dashboard/', views.dashboard, name='dashboard'),
]
