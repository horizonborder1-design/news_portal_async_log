from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from news.models import Post, Subscription

class Command(BaseCommand):
    help = 'Отправляет еженедельную подборку статей подписчикам'

    def handle(self, *args, **kwargs):
        week_ago = timezone.now() - timedelta(days=7)
        recent_articles = Post.objects.filter(created_at__gte=week_ago, post_type='AR')
        
        if not recent_articles.exists():
            self.stdout.write('Нет новых статей за неделю.')
            return

        subscriptions = Subscription.objects.select_related('user', 'category')
        sent_count = 0

        for sub in subscriptions:
            posts = recent_articles.filter(category=sub.category)
            if posts.exists():
                message = f'Здравствуйте! Вот новые статьи в категории "{sub.category.name}" за неделю:\n\n'
                for post in posts:
                    url = f'http://127.0.0.1:8000{reverse("news_edit", args=[post.pk])}'
                    message += f'• {post.title}: {url}\n'
                
                send_mail(
                    subject=f'Еженедельная подборка: {sub.category.name}',
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[sub.user.email],
                    fail_silently=False,
                )
                sent_count += 1

        self.stdout.write(self.style.SUCCESS(f'Рассылка отправлена {sent_count} пользователям.'))