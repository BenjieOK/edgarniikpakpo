from django.conf import settings
from django.core.mail import send_mail
from rest_framework.generics import CreateAPIView

from .serializers import ContactMessageSerializer


class ContactMessageCreateView(CreateAPIView):
    serializer_class = ContactMessageSerializer

    def perform_create(self, serializer):
        message = serializer.save()
        full_name = f"{message.first_name} {message.last_name}".strip()
        subject = f"New website message from {full_name}"
        body = (
            f"You have a new message from the contact form on the website.\n\n"
            f"Name: {full_name}\n"
            f"Email: {message.email}\n"
            f"Phone: {message.phone or '(none)'}\n\n"
            f"Message:\n{message.message}"
        )
        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_RECIPIENT_EMAIL],
            fail_silently=True,
        )
