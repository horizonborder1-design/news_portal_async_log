from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
from .models import Post, Subscription

@shared_task
def send_new_article_notification(article_id):
    try:
        article = Post.objects.select_related('category').get(id=article_id)
        if article.post_type == 'AR' and article.category:
            subscribers = Subscription.objects.filter(category=article.category).select_related('user')
            article_url = f'http://127.0.0.1:8000/news/articles/{article.id}/edit/'
            preview = article.text[:150] + '...' if len(article.text) > 150 else article.text

            for sub in subscribers:
                send_mail(
                    subject=f'📰 Новая статья в "{article.category.name}"',
                    message=f'Заголовок: {article.title}\n\n{preview}\n\nЧитать: {article_url}',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[sub.user.email],
                    fail_silently=False,
                )
    except Post.DoesNotExist:
        pass

@shared_task
def send_weekly_digest():
    week_ago = timezone.now() - timedelta(days=7)
    recent_articles = Post.objects.filter(created_at__gte=week_ago, post_type='AR')
    
    if not recent_articles.exists():
        return

    subscriptions = Subscription.objects.select_related('user', 'category')
    for sub in subscriptions:
        posts = recent_articles.filter(category=sub.category)
        if posts.exists():
            message = f'📅 Еженедельная подборка: {sub.category.name}\n\n'
            for post in posts:
                url = f'http://127.0.0.1:8000/news/articles/{post.id}/edit/'
                message += f'• {post.title}: {url}\n'
            
            send_mail(
                subject=f'Еженедельная подборка: {sub.category.name}',
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[sub.user.email],
                fail_silently=False,
            )