@"
# 🔑 OTP Login Project (Django)

This is a **Django-based OTP Authentication system**.  
Users can log in using **One-Time Passwords (OTP)** sent via **Email/SMS** instead of traditional passwords.  

---

## 🚀 Features
- User signup & login  
- OTP generation (6-digit code)  
- OTP sent via Email (SMTP) or SMS  
- OTP expiry (time-based)  
- Secure login without storing plain passwords  

---

## 🛠️ Tech Stack
- Python 3.x  
- Django 5.x  
- SQLite (default DB)  
- SMTP (for Email OTP)  
- Twilio / Fast2SMS (for SMS OTP if enabled)  

---

## 📂 Project Structure
otp_login_project/
│── auth_app/ # Main authentication app
│── templates/ # Login & signup templates
│── otp_login_project/ # Project settings
│── manage.py
│── README.md
│── .gitignore