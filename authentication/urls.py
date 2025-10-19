from django.urls import path
from . import views

urlpatterns = [
    path('account-activation-done/', views.AccountActivationDoneView.as_view(), name='account-activation-done'),
    path('account-deleted/', views.AccountDeletedView.as_view(), name='account-deleted'),
    path('activate-account/', views.ActivateAccountView.as_view(), name='activate-account'),
    path('change-password/', views.ChangePasswordView.as_view(), name='change-password'),
    path('create-new-account/', views.CreateNewAccountView.as_view(), name='create-new-account'),
    path('delete-account/', views.DeleteAccountView.as_view(), name='delete-account'),
    path('forgot-password/', views.ForgotPasswordView.as_view(), name='forgot-password'),
    path('password-reset-done/', views.PasswordResetDoneView.as_view(), name='password-reset-done'),
    path('reset-pass-mail-sent/', views.ResetPassMailSentView.as_view(), name='reset-pass-mail-sent'),
    path('reset-password/', views.ResetPasswordView.as_view(), name='reset-password'),
    path('sign-in/', views.SignInView.as_view(), name='sign-in'),

    # non template logics
    path('logout/', views.LogoutView.as_view(), name='logout'),
]
