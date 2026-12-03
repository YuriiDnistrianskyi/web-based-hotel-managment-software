from django.core.mail import send_mail


class EmailService:
    def send(self, message:str, subject=None, user=None, email=None):
        if not subject:
            subject = 'Booking in Hotel'

        user_email = user.email if user else email

        print('-' * 30)
        print('Test')
        print(subject)

        send_mail(
            subject=subject,
            message=message,
            from_email=None,
            recipient_list=[user_email],
            fail_silently=False
        )
