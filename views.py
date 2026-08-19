from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from django.core.mail import send_mail
from django.conf import settings

import random


# =========================
# REGISTER
# =========================

def register(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Empty fields
        if not username or not email or not password or not confirm_password:
            messages.error(request, 'Please fill all fields!')
            return redirect('register')

        # Password check
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')

        # Username check
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')

        # Email check
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return redirect('register')

        # Generate 6 digit OTP
        otp = str(random.randint(100000, 999999))

        # Store registration data temporarily in session
        request.session['register_username'] = username
        request.session['register_email'] = email
        request.session['register_password'] = password
        request.session['register_otp'] = otp

        # Send OTP to email
        try:

            send_mail(
                subject='AI Learn - Email Verification OTP',

                message=(
                    f'Hello {username},\n\n'
                    f'Your AI Learn registration OTP is: {otp}\n\n'
                    f'This OTP is required to verify your email address.\n'
                    f'Please do not share this OTP with anyone.\n\n'
                    f'Thank you,\n'
                    f'AI Learn'
                ),

                from_email=settings.DEFAULT_FROM_EMAIL,

                recipient_list=[email],

                fail_silently=False,
            )

        except Exception as e:

            print("EMAIL ERROR:", e)

            messages.error(
                request,
                'Unable to send OTP. Please check your email settings.'
            )

            return redirect('register')

        messages.success(
            request,
            'OTP sent successfully to your email!'
        )

        return redirect('verify_otp')

    return render(request, 'register.html')


# =========================
# VERIFY OTP
# =========================

def verify_otp(request):

    if 'register_otp' not in request.session:

        messages.error(
            request,
            'Please register first.'
        )

        return redirect('register')

    if request.method == 'POST':

        entered_otp = request.POST.get(
            'otp',
            ''
        ).strip()

        saved_otp = request.session.get(
            'register_otp'
        )

        if entered_otp == saved_otp:

            username = request.session.get(
                'register_username'
            )

            email = request.session.get(
                'register_email'
            )

            password = request.session.get(
                'register_password'
            )

            # Create user after OTP verification
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            user.is_active = True
            user.save()

            # Remove registration data from session
            request.session.pop(
                'register_username',
                None
            )

            request.session.pop(
                'register_email',
                None
            )

            request.session.pop(
                'register_password',
                None
            )

            request.session.pop(
                'register_otp',
                None
            )

            messages.success(
                request,
                'Email verified! Account created successfully.'
            )

            return redirect('login')

        else:

            messages.error(
                request,
                'Invalid OTP! Please enter the correct OTP.'
            )

            return redirect('verify_otp')

    return render(
        request,
        'verify_otp.html'
    )


# =========================
# LOGIN
# =========================

def user_login(request):

    if request.method == 'POST':

        username = request.POST.get(
            'username',
            ''
        ).strip()

        password = request.POST.get(
            'password',
            ''
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect('dashboard')

        else:

            messages.error(
                request,
                'Invalid username or password!'
            )

            return redirect('login')

    return render(
        request,
        'login.html'
    )


# =========================
# LOGOUT
# =========================

def user_logout(request):

    logout(request)

    return redirect('login')
