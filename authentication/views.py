from django.shortcuts import render, redirect
from django.views import View
from django.views.generic import TemplateView
from django.contrib import messages
from django.contrib.messages import get_messages
from django.db import connection
from django.db import transaction
from django.utils import timezone
import uuid
import datetime
from django.conf import settings
from django.core.mail import send_mail
import re
from django.contrib.auth.hashers import check_password, make_password

class AccountActivationDoneView(TemplateView):
    template_name = 'authentication/account-activation-done.html'


class AccountDeletedView(TemplateView):
    template_name = 'authentication/account-deleted.html'


class ActivateAccountView(View):
    template_name = 'authentication/activate-account.html'

    def get(self, request, *_, **__):
        token = request.GET.get('token')
        token = token.strip() if token else ''
        if token:
            return self._process_activation(request, token)

        return render(request, self.template_name, {'token': None})

    def post(self, request, *_, **__):
        action = request.POST.get('action', '').strip().lower()

        if action == 'activate':
            token = request.POST.get('token', '').strip()
            if token:
                return self._process_activation(request, token)
            messages.error(request, "Please provide the activation token.")
            return render(request, self.template_name, {'token': None})

        if action == 'resend':
            email = request.POST.get('email', '').strip()
            if not email:
                messages.error(request, "Please provide your email address.")
                return render(request, self.template_name, {'token': None})

            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, is_active FROM users WHERE email = %s LIMIT 1",
                        [email.lower()],
                    )
                    user_row = cursor.fetchone()

                if not user_row:
                    messages.error(request, "No account found with that email.")
                    return render(request, self.template_name, {'token': None})

                user_id_db, is_active = user_row
                if is_active:
                    messages.info(request, "This account is already active.")
                    return render(request, self.template_name, {'token': None})

                token_val = uuid.uuid4().hex
                expiry = timezone.now() + datetime.timedelta(days=1)

                # Insert token inside a transaction
                
                with connection.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO tokens (token_id, user_id, expiry, is_used) VALUES (%s, %s, %s, %s)",
                        [token_val, user_id_db, expiry, False],
                    )

                activation_page = request.build_absolute_uri(request.path)
                from_email = getattr(settings, "DEFAULT_FROM_EMAIL", getattr(settings, "EMAIL_HOST_USER", None) or "noreply@example.com")
                to_email = email.lower()

                subject = "Activate your TourDibo account"
                text_body = f"Activate your account at {activation_page} using this token: {token_val}"

                try:
                    send_mail(
                        subject=subject,
                        message=text_body,
                        from_email=from_email,
                        recipient_list=[to_email],
                        fail_silently=False,
                    )
                except Exception:
                    messages.error(request, "Failed to resend activation email. Please try again.")
                    return render(request, self.template_name, {'token': None})

                messages.success(request, "A new activation email has been sent to your address.")
                return render(request, self.template_name, {'token': None})

            except Exception:
                messages.error(request, "An error occurred while resending the activation email. Please try again.")
                return render(request, self.template_name, {'token': None})

    def _process_activation(self, request, token):
        context = {'token': token}

        if not token:
            messages.error(request, "Invalid activation token.")
            context['activation_status'] = 'invalid'
            return render(request, self.template_name, context)

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, user_id, expiry, is_used FROM tokens WHERE token_id = %s LIMIT 1",
                    [token],
                )
                row = cursor.fetchone()

            if not row:
                messages.error(request, "Invalid or expired activation token.")
                context['activation_status'] = 'invalid'
                return render(request, self.template_name, context)

            token_id, user_id, expiry, is_used = row

            if is_used:
                messages.info(request, "This activation token has already been used.")
                context['activation_status'] = 'already_active'
                return render(request, self.template_name, context)

            now = timezone.now()
            if expiry is not None:
                try:
                    expiry_dt = expiry
                    # If expiry was returned as a string, try to parse it
                    if isinstance(expiry_dt, str):
                        try:
                            expiry_dt = datetime.datetime.fromisoformat(expiry_dt)
                        except Exception:
                            # fallback to common DB string format without timezone
                            expiry_dt = datetime.datetime.strptime(expiry_dt, "%Y-%m-%d %H:%M:%S")
                    # If the datetime is naive, make it timezone-aware using current timezone
                    if timezone.is_naive(expiry_dt):
                        expiry_dt = timezone.make_aware(expiry_dt, timezone.get_current_timezone())
                except Exception:
                    messages.error(request, "Invalid activation token.")
                    context['activation_status'] = 'invalid'
                    return render(request, self.template_name, context)

                if expiry_dt < now:
                    messages.error(request, "Activation token has expired.")
                    context['activation_status'] = 'expired'
                    return render(request, self.template_name, context)

            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, is_active FROM users WHERE id = %s LIMIT 1",
                        [user_id],
                    )
                    user_row = cursor.fetchone()
                    if not user_row:
                        messages.error(request, "Associated user not found for this token.")
                        context['activation_status'] = 'invalid'
                        return render(request, self.template_name, context)

                    user_id_db, is_active = user_row
                    if is_active:
                        cursor.execute(
                            "UPDATE tokens SET is_used = true WHERE id = %s",
                            [token_id],
                        )
                        messages.info(request, "Account is already active.")
                        context['activation_status'] = 'already_active'
                        return render(request, self.template_name, context)

                    cursor.execute(
                        "UPDATE users SET is_active = true WHERE id = %s",
                        [user_id_db],
                    )
                    cursor.execute(
                        "UPDATE tokens SET is_used = true WHERE id = %s",
                        [token_id],
                    )

                messages.success(request, "Your account has been activated.")
                context['activation_status'] = 'success'
                return redirect('account-activation-done')

            except Exception:
                messages.error(request, "Failed to activate account. Please try again.")
                context['activation_status'] = 'invalid'
                return render(request, self.template_name, context)

        except Exception:
            messages.error(request, "An error occurred while activating your account.")
            context['activation_status'] = 'invalid'
            return render(request, self.template_name, context)


class ChangePasswordView(TemplateView):
    template_name = 'authentication/change-password.html'

    def get(self, request, *_, **__):
        # allow both Django-authenticated users and session-based users
        if not (request.session.get('user_id') or (getattr(request, 'user', None) and request.user.is_authenticated)):
            messages.error(request, "You must be signed in to change your password.")
            return redirect('sign-in')

        role = None
        
        if hasattr(request, 'user_data') and request.user_data:
            role = request.user_data.get('role')
            
        if role == 'admin':
            base = 'admin/admin-dashboard-base.html'
        elif role == 'guide':
            base = 'guide/guide-dashboard-base.html'
        elif role == 'tourist':
            base = 'tourist/tourist-dashboard-base.html'
        else:
            base = 'base.html'
            
        return render(request, 'authentication/change-password.html', {'base_template': base})
    
    def post(self, request, *_, **__):
        # allow both Django-authenticated users and session-based users
        if not (request.session.get('user_id') or (getattr(request, 'user', None) and request.user.is_authenticated)):
            messages.error(request, "You must be signed in to change your password.")
            return redirect('sign-in')

        current_password = request.POST.get('current_password', '').strip()
        new_password = request.POST.get('new_password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        if not current_password or not new_password or not confirm_password:
            messages.error(request, "All password fields are required.")
            return render(request, self.template_name)

        if new_password != confirm_password:
            messages.error(request, "New password and confirmation do not match.")
            return render(request, self.template_name)

        if len(new_password) < 8 or not re.search(r'[A-Z]', new_password) or not re.search(r'\d', new_password) or not re.search(r'[^A-Za-z0-9]', new_password):
            messages.error(request, "Password must be at least 8 characters and include an uppercase letter, a number and a special character.")
            return render(request, self.template_name)

        user_id = request.session.get('user_id') or getattr(request.user, 'id', None)
        if not user_id:
            user_data = getattr(request.user, 'user_data', None)
            if user_data:
                user_id = getattr(user_data, 'id', None) or getattr(user_data, 'pk', None)

        if not user_id:
            messages.error(request, "Unable to identify user. Please sign in again.")
            return redirect('sign-in')

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT password_hash FROM users WHERE id = %s LIMIT 1", [user_id])
                row = cursor.fetchone()

            if not row:
                messages.error(request, "User record not found.")
                return render(request, self.template_name)

            (stored_hash,) = row

            # verify current password using Django's checker
            if not check_password(current_password, stored_hash):
                messages.error(request, "Current password is incorrect.")
                return render(request, self.template_name)

            new_hash = make_password(new_password)

            
            with connection.cursor() as cursor:
                cursor.execute(
                    "UPDATE users SET password_hash = %s WHERE id = %s",
                    [new_hash, user_id],
                )

            messages.success(request, "Your password has been updated successfully.")
            return render(request, self.template_name)

        except Exception as exc:
            messages.error(request, "An error occurred while updating your password. Please try again.")
            return render(request, self.template_name)


class CreateNewAccountView(TemplateView):
    template_name = 'authentication/create-new-account.html'

    def get(self, request, *_, **__):
        return render(request, self.template_name)

    def post(self, request, *_, **__):
        name = request.POST.get('name', '').strip()
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        terms = request.POST.get('terms')

        if not name or not username or not email or not phone or not password or not confirm_password:
            messages.error(request, "All fields are required.")
            return render(request, self.template_name)

        if password != confirm_password:
            messages.error(request, "Password and confirmation do not match.")
            return render(request, self.template_name)

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messages.error(request, "Please provide a valid email address.")
            return render(request, self.template_name)

        if len(password) < 8 or not re.search(r'[A-Z]', password) or not re.search(r'\d', password) or not re.search(r'[^A-Za-z0-9]', password):
            messages.error(request, "Password must be at least 8 characters and include an uppercase letter, a number and a special character.")
            return render(request, self.template_name)

        if not terms:
            messages.error(request, "You must agree to the Terms of Service and Privacy Policy.")
            return render(request, self.template_name)

        try:
            username_lower = username.lower()
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, email, username FROM users WHERE LOWER(email) = %s OR LOWER(username) = %s LIMIT 1",
                    [email, username_lower],
                )
                existing = cursor.fetchone()

            if existing:
                _, existing_email, existing_username = existing
                if existing_email and existing_email.lower() == email:
                    messages.error(request, "An account with that email already exists.")
                elif existing_username and existing_username.lower() == username_lower:
                    messages.error(request, "That username is already taken.")
                else:
                    messages.error(request, "An account with those details already exists.")
                return render(request, self.template_name)

            password_hash = make_password(password)
            created_at = timezone.now()

            # create user and activation token inside a transaction
            
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO users (name, username, email, phone, password_hash, is_active, created_at) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    [name, username_lower, email, phone, password_hash, False, created_at],
                )

            with connection.cursor() as cursor:
                cursor.execute("SELECT id FROM users WHERE email = %s LIMIT 1", [email])
                row = cursor.fetchone()
                if not row:
                    raise Exception("Failed to retrieve newly created user id.")
                user_id = row[0]

            token_val = uuid.uuid4().hex
            expiry = timezone.now() + datetime.timedelta(days=1)

            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO tokens (token_id, user_id, expiry, is_used) VALUES (%s, %s, %s, %s)",
                    [token_val, user_id, expiry, False],
                )

            activation_page = request.build_absolute_uri('/authentication/activate-account/')
            from_email = getattr(settings, "DEFAULT_FROM_EMAIL", getattr(settings, "EMAIL_HOST_USER", None) or "noreply@example.com")
            subject = "Activate your TourDibo account"
            
            text_body = f"Activate your account at {activation_page} using this token: {token_val}"


            try:
                send_mail(
                    subject=subject,
                    message=text_body,
                    from_email=from_email,
                    recipient_list=[email],
                    fail_silently=False,
                )
            except Exception as exc:
                messages.error(request, "Account created but failed to send activation email. Please contact support.")
                return render(request, self.template_name)

            messages.success(request, "Account created successfully. An activation email has been sent to your address.")
            return redirect('/authentication/activate-account/')

        except Exception as exc:
            messages.error(request, "An error occurred while creating your account. Please try again.")
            return render(request, self.template_name)


class DeleteAccountView(View):
    template_name = 'authentication/delete-account.html'

    def get(self, request, *_, **__):
        user_id = request.session.get('user_id') or getattr(request.user, 'id', None)
        if not user_id:
            messages.error(request, "You must be signed in to delete your account.")
            return redirect('sign-in')
        return render(request, self.template_name)

    def post(self, request, *_, **__):
        user_id = request.session.get('user_id') or getattr(request.user, 'id', None)
        if not user_id:
            messages.error(request, "You must be signed in to delete your account.")
            return redirect('sign-in')

        password = request.POST.get('password', '').strip()
        if not password:
            messages.error(request, 'Password is required to confirm deletion.')
            return render(request, self.template_name)

        try:
            with connection.cursor() as cursor:
                cursor.execute('SELECT password_hash FROM users WHERE id = %s LIMIT 1', [user_id])
                row = cursor.fetchone()

            if not row:
                messages.error(request, 'User record not found.')
                return render(request, self.template_name)

            (stored_hash,) = row
            if not check_password(password, stored_hash):
                messages.error(request, 'Password is incorrect.')
                return render(request, self.template_name)

            # Perform deletions inside a transaction. Delete tokens first to avoid FK issues.
            try:
                with transaction.atomic():
                    with connection.cursor() as cursor:
                        cursor.execute('DELETE FROM tokens WHERE user_id = %s', [user_id])
                        # delete the user record
                        cursor.execute('DELETE FROM users WHERE id = %s', [user_id])

                # clear session and sign out
                try:
                    request.session.pop('user_id', None)
                    request.session.flush()
                except Exception:
                    # session flush failure shouldn't block the flow
                    pass

                messages.success(request, 'Your account has been deleted.')
                return redirect('account-deleted')

            except Exception as exc:
                messages.error(request, 'Failed to delete account. There may be related data that must be removed first. Please contact support.')
                return render(request, self.template_name)

        except Exception as exc:
            messages.error(request, 'An error occurred while deleting your account. Please try again.')
            return render(request, self.template_name)


class ForgotPasswordView(View):
    template_name = 'authentication/forgot-password.html'

    def get(self, request, *_, **__):
        return render(request, self.template_name)

    def post(self, request, *_, **__):
        email = request.POST.get('email', '').strip().lower()

        if not email:
            messages.error(request, "Please provide your email address.")
            return render(request, self.template_name)

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messages.error(request, "Please provide a valid email address.")
            return render(request, self.template_name)

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, is_active FROM users WHERE email = %s LIMIT 1",
                    [email],
                )
                user_row = cursor.fetchone()

            if not user_row:
                # Don't reveal if email exists or not (security best practice)
                messages.success(request, "If an account exists with that email, a password reset link has been sent.")
                return redirect('reset-pass-mail-sent')

            user_id, is_active = user_row

            if not is_active:
                messages.error(request, "This account is not active. Please activate your account first.")
                return render(request, self.template_name)

            # Generate password reset token
            token_val = uuid.uuid4().hex
            expiry = timezone.now() + datetime.timedelta(hours=1)  # 1 hour expiry for password reset

            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO tokens (token_id, user_id, expiry, is_used) VALUES (%s, %s, %s, %s)",
                    [token_val, user_id, expiry, False],
                )

            # Send password reset email
            reset_page = request.build_absolute_uri('/authentication/reset-password/')
            reset_link = f"{reset_page}?token={token_val}"
            from_email = getattr(settings, "DEFAULT_FROM_EMAIL", getattr(settings, "EMAIL_HOST_USER", None) or "noreply@example.com")
            
            subject = "Reset Your TourDibo Password"
            text_body = f"""Hello,

                You requested to reset your password for your TourDibo account.

                Click the link below to reset your password:
                {reset_link}

                Or use this token: {token_val}

                This link will expire in 1 hour.

                If you didn't request this, please ignore this email.

                Best regards,
                TourDibo Team"""

            try:
                send_mail(
                    subject=subject,
                    message=text_body,
                    from_email=from_email,
                    recipient_list=[email],
                    fail_silently=False,
                )
            except Exception:
                messages.error(request, "Failed to send password reset email. Please try again.")
                return render(request, self.template_name)

            messages.success(request, "If an account exists with that email, a password reset link has been sent.")
            return redirect('reset-pass-mail-sent')

        except Exception:
            messages.error(request, "An error occurred. Please try again.")
            return render(request, self.template_name)


class PasswordResetDoneView(TemplateView):
    template_name = 'authentication/password-reset-done.html'


class ResetPassMailSentView(TemplateView):
    template_name = 'authentication/reset-pass-mail-sent.html'


class ResetPasswordView(View):
    template_name = 'authentication/reset-password.html'

    def get(self, request, *_, **__):
        token = request.GET.get('token', '').strip()
        
        if token:
            # Verify token is valid and not expired
            try:
                with connection.cursor() as cursor:
                    cursor.execute(
                        "SELECT id, user_id, expiry, is_used FROM tokens WHERE token_id = %s LIMIT 1",
                        [token],
                    )
                    row = cursor.fetchone()

                if not row:
                    messages.error(request, "Invalid or expired password reset token.")
                    return redirect('forgot-password')

                token_id, user_id, expiry, is_used = row

                if is_used:
                    messages.error(request, "This password reset token has already been used.")
                    return redirect('forgot-password')

                # Check if token is expired
                now = timezone.now()
                if expiry is not None:
                    try:
                        expiry_dt = expiry
                        if isinstance(expiry_dt, str):
                            try:
                                expiry_dt = datetime.datetime.fromisoformat(expiry_dt)
                            except Exception:
                                expiry_dt = datetime.datetime.strptime(expiry_dt, "%Y-%m-%d %H:%M:%S")
                        
                        if timezone.is_naive(expiry_dt):
                            expiry_dt = timezone.make_aware(expiry_dt, timezone.get_current_timezone())
                        
                        if expiry_dt < now:
                            messages.error(request, "Password reset token has expired. Please request a new one.")
                            return redirect('forgot-password')
                    except Exception:
                        messages.error(request, "Invalid password reset token.")
                        return redirect('forgot-password')

                return render(request, self.template_name, {'token': token})

            except Exception:
                messages.error(request, "An error occurred. Please try again.")
                return redirect('forgot-password')
        
        # No token provided
        messages.error(request, "Password reset token is required.")
        return redirect('forgot-password')

    def post(self, request, *_, **__):
        token = request.POST.get('token') or request.GET.get('token', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()

        if not token:
            messages.error(request, "Password reset token is required.")
            return redirect('forgot-password')

        if not password or not confirm_password:
            messages.error(request, "All password fields are required.")
            return render(request, self.template_name, {'token': token})

        if password != confirm_password:
            messages.error(request, "Password and confirmation do not match.")
            return render(request, self.template_name, {'token': token})

        if len(password) < 8 or not re.search(r'[A-Z]', password) or not re.search(r'\d', password) or not re.search(r'[^A-Za-z0-9]', password):
            messages.error(request, "Password must be at least 8 characters and include an uppercase letter, a number and a special character.")
            return render(request, self.template_name, {'token': token})

        try:
            # Verify token and get user
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, user_id, expiry, is_used FROM tokens WHERE token_id = %s LIMIT 1",
                    [token],
                )
                row = cursor.fetchone()

            if not row:
                messages.error(request, "Invalid or expired password reset token.")
                return redirect('forgot-password')

            token_id, user_id, expiry, is_used = row

            if is_used:
                messages.error(request, "This password reset token has already been used.")
                return redirect('forgot-password')

            # Check if token is expired
            now = timezone.now()
            if expiry is not None:
                try:
                    expiry_dt = expiry
                    if isinstance(expiry_dt, str):
                        try:
                            expiry_dt = datetime.datetime.fromisoformat(expiry_dt)
                        except Exception:
                            expiry_dt = datetime.datetime.strptime(expiry_dt, "%Y-%m-%d %H:%M:%S")
                    
                    if timezone.is_naive(expiry_dt):
                        expiry_dt = timezone.make_aware(expiry_dt, timezone.get_current_timezone())
                    
                    if expiry_dt < now:
                        messages.error(request, "Password reset token has expired. Please request a new one.")
                        return redirect('forgot-password')
                except Exception:
                    messages.error(request, "Invalid password reset token.")
                    return redirect('forgot-password')

            # Hash new password
            password_hash = make_password(password)

            # Update password and mark token as used
            with transaction.atomic():
                with connection.cursor() as cursor:
                    cursor.execute(
                        "UPDATE users SET password_hash = %s WHERE id = %s",
                        [password_hash, user_id],
                    )
                    cursor.execute(
                        "UPDATE tokens SET is_used = true WHERE id = %s",
                        [token_id],
                    )

            messages.success(request, "Your password has been reset successfully.")
            return redirect('password-reset-done')

        except Exception:
            messages.error(request, "An error occurred while resetting your password. Please try again.")
            return render(request, self.template_name, {'token': token})


class SignInView(View):
    template_name = 'authentication/sign-in.html'

    def get(self, request, *_, **__):
        # Render the sign-in page; allow optional next param
        return render(request, self.template_name)

    def post(self, request, *_, **__):
        identifier = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        next_url = request.POST.get('next') or request.GET.get('next') or '/'

        if not identifier or not password:
            messages.error(request, 'Email/username and password are required.')
            return render(request, self.template_name)

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT id, password_hash, is_active FROM users WHERE LOWER(username) = %s OR LOWER(email) = %s LIMIT 1",
                    [identifier.lower(), identifier.lower()],
                )
                row = cursor.fetchone()

            if not row:
                messages.error(request, 'Invalid credentials.')
                return render(request, self.template_name)

            user_id, stored_hash, is_active = row

            if not stored_hash or not check_password(password, stored_hash):
                messages.error(request, 'Invalid credentials.')
                return render(request, self.template_name)

            if not is_active:
                messages.error(request, 'Account is not active. Please activate your account.')
                return render(request, self.template_name)

            # sign in: store minimal session info
            request.session['user_id'] = user_id
            messages.success(request, 'Signed in successfully.')
            
            # fetch role and redirect to appropriate dashboard
            with connection.cursor() as cursor:
                cursor.execute("SELECT role FROM users WHERE id = %s LIMIT 1", [user_id])
                row = cursor.fetchone()

            role = (row[0].lower() if row and row[0] else None)

            request.session['role'] = role

            if role in ('admin', 'tourist', 'guide'):
                return redirect(f'/{role}/dashboard/')

            return redirect(next_url)

        except Exception as exc:
            messages.error(request, 'An error occurred while signing in. Please try again.')
            return render(request, self.template_name)


class LogoutView(View):
    def get(self, request, *_, **__):
        return self._perform_logout(request)

    def post(self, request, *_, **__):
        return self._perform_logout(request)

    def _perform_logout(self, request):
        try:
            request.session.pop('user_id', None)
            # consume any queued messages so they don't carry over after session flush
            try:
                list(get_messages(request))
            except Exception:
                pass
            request.session.flush()
        except Exception as exc:
            messages.error(request, "An error occurred while signing out. Please try again.")
            return redirect('sign-in')

        messages.success(request, "You have been signed out.")
        return redirect('sign-in')