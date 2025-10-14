from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView

class LogoutView(View):
    def get(self, request):
        request.session.flush()
        return redirect('homepage')


class AccountActivationDoneView(TemplateView):
    template_name = 'authentication/account-activation-done.html'


class AccountDeletedView(TemplateView):
    template_name = 'authentication/account-deleted.html'


class ActivateAccountView(TemplateView):
    template_name = 'authentication/activate-account.html'


class ChangePasswordView(TemplateView):
    template_name = 'authentication/change-password.html'


class CreateNewAccountView(TemplateView):
    template_name = 'authentication/create-new-account.html'


class DeleteAccountView(TemplateView):
    template_name = 'authentication/delete-account.html'


class ForgotPasswordView(TemplateView):
    template_name = 'authentication/forgot-password.html'


class PasswordResetDoneView(TemplateView):
    template_name = 'authentication/password-reset-done.html'


class ResetPassMailSentView(TemplateView):
    template_name = 'authentication/reset-pass-mail-sent.html'


class ResetPasswordView(TemplateView):
    template_name = 'authentication/reset-password.html'


class SignInView(TemplateView):
    template_name = 'authentication/sign-in.html'
