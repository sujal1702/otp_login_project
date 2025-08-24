🔐 Django OTP Login Project

A Django project that provides **OTP-based login authentication**.  
Instead of traditional username-password login, users can log in by entering an **OTP (One-Time Password)** sent to their email (or SMS if configured).

---

## 🚀 Features

- 📩 **Send OTP via Email** (using Django Email backend or Gmail SMTP).
- 📱 **Send OTP via SMS** (optional, using third-party APIs like Twilio).
- 🔑 **Secure Login** – OTP is randomly generated (6-digit).
- ⏳ **Expiry Time** – OTPs expire after a short duration.
- 🛡 **User Authentication** – Only verified users can access the dashboard.
- ⚡ **Reusable** – Can be integrated into any Django project easily.

---

## 🛠️ Tech Stack

- **Backend**: Django 5.x
- **Database**: SQLite (default, can be replaced with PostgreSQL/MySQL)
- **Email Service**: Gmail SMTP (default) / Any SMTP provider
- **SMS Gateway (Optional)**: Twilio, Fast2SMS, Nexmo etc.

---

## 📂 Project Structure

otp_login_project/
│── auth_app/ # Main authentication app
│ ├── models.py # OTP model
│ ├── views.py # Logic for login & OTP verification
│ ├── urls.py # Routes for login/verify
│ ├── templates/ # HTML templates (login, otp input)
│ └── forms.py # Forms for user input
│
│── otp_login_project/ # Project settings
│ ├── settings.py # Django settings (SMTP config)
│ └── urls.py # Main URL routing
│
│── manage.py # Django entry point
