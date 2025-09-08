from djoser.email import (
    ActivationEmail,
    ConfirmationEmail, 
    PasswordResetEmail, 
    PasswordChangedConfirmationEmail, 
    UsernameResetEmail, 
    UsernameChangedConfirmationEmail
)


class CustomActivationEmail(ActivationEmail):
    template_name = 'accounts/email/activation_email.html'

