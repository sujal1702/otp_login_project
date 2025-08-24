from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model, authenticate, login
from django.views.decorators.csrf import csrf_protect
from django.utils import timezone
from datetime import timedelta
from .utils import generate_otp, send_otp_email

User = get_user_model()

@csrf_protect
def signup_view(request):
    """
    Form has: username, email, password.
    On submit: create inactive user -> send OTP -> go to verify page.
    """
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        if not username or not email or not password:
            messages.error(request, "All fields are required.")
            return render(request, "signup.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, "signup.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, "signup.html")

        # Create user inactive until OTP verified
        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_active = False
        user.save()

        # Generate + email OTP to the email entered in the form
        code = generate_otp(user)
        try:
            send_otp_email(user.email, code)
        except Exception as e:
            user.delete()
            messages.error(request, f"Failed to send OTP email: {e}")
            return render(request, "signup.html")

        request.session["pending_username"] = user.username
        messages.success(request, f"OTP sent to {user.email}. Please verify.")
        return redirect("verify_signup_otp")

    return render(request, "signup.html")


@csrf_protect
def verify_signup_otp_view(request):
    username = request.session.get("pending_username")
    if not username:
        messages.info(request, "Please sign up first.")
        return redirect("signup")

    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        messages.error(request, "User not found. Start over.")
        return redirect("signup")

    if request.method == "POST":
        code = request.POST.get("otp", "").strip()
        if not code:
            messages.error(request, "Enter the OTP.")
            return render(request, "verify_signup_otp.html", {"email": user.email})

        from .models import OTP
        otp = OTP.objects.filter(user=user, code=code).order_by("-created_at").first()

        if otp and timezone.now() <= otp.created_at + timedelta(minutes=5):
            user.is_active = True
            user.save()
            login(request, user)
            request.session.pop("pending_username", None)
            messages.success(request, "Email verified. You’re logged in!")
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid or expired OTP.")

    return render(request, "verify_signup_otp.html", {"email": user.email})


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect("signup")
    return render(request, "dashboard.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user and user.is_active:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid credentials or account not verified.")
    return render(request, "login.html")
