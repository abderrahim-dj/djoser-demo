# Djoser Demo

A simple Django REST API demo project showcasing authentication using **Djoser** — a powerful library that provides ready-to-use authentication endpoints for Django REST Framework.

This project is built following the [Djoser documentation](https://djoser.readthedocs.io/en/latest/) and demonstrates how to implement user registration, login, password reset, and email verification in a Django application.

## What is Djoser?

Djoser is a REST implementation of Django authentication system. It provides a set of Django REST Framework views to handle basic actions such as:

- 👤 User registration
- 🔐 Login/Logout
- 📧 Password reset via email
- ✅ Account activation
- 🔑 JWT or Token authentication

Instead of building these features from scratch, Djoser gives you production-ready endpoints out of the box!

## ✨ Key Features

- **Custom User Model**: Overrides Django's default User model to use **email authentication instead of username**
- **Multiple Authentication Options**: JWT, Token, and Session authentication
- **Email-based Authentication**: Users log in with their email address
- **Production Ready**: Built following Djoser best practices
- **Custom Email Messages**: Create custome email message templates

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/abderrahim-dj/djoser-demo.git
   cd djoser-demo
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables** (Important!)
   
   Create a `.env` file in the root directory (were the manage.py) and add your configuration:

   ```env
   # Email Configuration (Required for Djoser features)
   EMAIL_FROM=your-app@example.com
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the server**
   ```bash
   python manage.py runserver
   ```

## 📧 Email Configuration Guide

**Why do you need email configuration?**

Djoser uses email for important features like:
- Password reset links
- Account activation emails
- Email verification

### Setting up Email Variables

You **must** configure these three email variables in your `.env` file:

```env
EMAIL_FROM=noreply@yourapp.com        # The "from" address for emails
EMAIL_HOST_USER=your-email@gmail.com  # Your actual email address
EMAIL_HOST_PASSWORD=your-app-password # Your email password or app password
```

### For Gmail Users:

1. **Enable 2-Factor Authentication** on your Gmail account
2. **Generate an App Password**:
   - Go to Google Account settings
   - Security → 2-Step Verification → App passwords
   - Generate a password for "Mail"
   - Use this app password (not your regular password) in `EMAIL_HOST_PASSWORD`

## 🛠️ Configuration Process

### Step 1: Environment Setup
1. Copy the example `.env` configuration above
2. Replace placeholder values with your actual credentials
3. **Never commit your `.env` file to Git!**

### Step 2: Email Testing
Test your email configuration:
```bash
python manage.py shell
```
```python
from django.core.mail import send_mail
send_mail('Test', 'Test message', 'from@example.com', ['to@example.com'])
```

### Step 3: Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # Optional: for admin access
```

## 📚 API Endpoints

This project provides three different authentication approaches:

### API v1 - Standard Djoser (Session/Cookie Auth)
Base URL: `/api/v1/`

- `POST /api/v1/users/` - Register new user
- `POST /api/v1/users/activation/` - Activate user account
- `GET /api/v1/users/me/` - Get current user info
- `POST /api/v1/users/reset_password/` - Request password reset
- `POST /api/v1/users/reset_password_confirm/` - Confirm password reset
- `POST /api/v1/users/set_password/` - Change password

### API v2 - JWT Authentication
Base URL: `/api/v2/`

- `POST /api/v2/jwt/create/` - Login (get JWT token)
- `POST /api/v2/jwt/refresh/` - Refresh JWT token
- `POST /api/v2/jwt/verify/` - Verify JWT token

### API v3 - Token Authentication
Base URL: `/api/v3/`

- `POST /api/v3/token/login/` - Login (get auth token)
- `POST /api/v3/token/logout/` - Logout (invalidate token)

## 🔑 Custom User Model

This project **overrides Django's default User model** to enable **email-based authentication**:

- Users register and login with their **email address** instead of username
- The email field is set as the unique identifier
- Username field is optional or removed entirely

### Example Registration:
```json
{
  "email": "user@example.com",
  "password": "secure_password123"
}
```

### Example Login:
```json
{
  "email": "user@example.com", 
  "password": "secure_password123"
}
```

## 📖 Learn More

- [Djoser Documentation](https://djoser.readthedocs.io/en/latest/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [JWT Authentication](https://django-rest-framework-simplejwt.readthedocs.io/en/latest/)
- [Custom User Models in Django](https://docs.djangoproject.com/en/stable/topics/auth/customizing/#substituting-a-custom-user-model)
s

---

**Questions?** Check the [Djoser documentation](https://djoser.readthedocs.io/en/latest/) or open an issue!
