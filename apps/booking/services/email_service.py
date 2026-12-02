from django.core.mail import send_mail


class EmailService:
    def send(self, message:str, subject=None, user=None, user_email=None):
        if not subject:
            subject = 'Booking in Hotel'

        send_mail(
            subject=subject,
            message=message,
            from_email=None,
            recipient_list=[user_email or user.email],
            fail_silently=False
        )
