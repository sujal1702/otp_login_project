import random
from django.core.mail import send_mail
from django.conf import settings
from .models import OTP

def generate_otp(user):
    code = f"{random.randint(100000, 999999)}"   # 6 digits
    OTP.objects.create(user=user, code=code)     # created_at auto
    return code

def send_otp_email(to_email: str, code: str):
    subject = "Your OTP Code"
    message = f"Your OTP is {code}. It expires in 5 minutes."
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [to_email], fail_silently=False)
