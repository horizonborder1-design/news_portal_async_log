from django.db.models.signals import post_save
from django.dispatch import receiver
from allauth.account.signals import user_signed_up
from django.core.mail import send_mail
from django.conf import settings

from .models import Post
from .tasks import send_new_article_notification


@receiver(user_signed_up)
def send_welcome_email(sender, request, user, **kwargs):
    send_mail(
        subject='Добро пожаловать в News Portal!',
        message='Привет! Спасибо за регистрацию.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )


@receiver(post_save, sender=Post)
def notify_subscribers_on_new_article(sender, instance, created, **kwargs):
    if created and instance.post_type == 'AR' and instance.category:
        send_new_article_notification.delay(instance.id)