from django.db import models
from django.contrib.auth.models import User, Group
from django.db.models.signals import post_save
from django.dispatch import receiver
from allauth.account.signals import user_signed_up


class Post(models.Model):
    NEWS = 'NE'
    ARTICLE = 'AR'
    TYPE_CHOICES = [(NEWS, 'Новость'), (ARTICLE, 'Статья')]

    title = models.CharField(max_length=200, verbose_name="Заголовок")
    text = models.TextField(verbose_name="Текст")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts', verbose_name="Автор")
    post_type = models.CharField(max_length=2, choices=TYPE_CHOICES, default=NEWS, verbose_name="Тип")
    

    category = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
        verbose_name="Категория"
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ['-created_at']


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Категория")

    def __str__(self):
        return self.name


class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subscribers')

    class Meta:
        unique_together = ('user', 'category')
        verbose_name = "Подписка"
        verbose_name_plural = "Подписки"



@receiver(user_signed_up)
def add_new_user_to_common_group(sender, request, user, **kwargs):
    common_group, created = Group.objects.get_or_create(name='common')
    user.groups.add(common_group)


@receiver(post_save, sender=User)
def add_admin_user_to_common(sender, instance, created, **kwargs):
    if created:
        common_group, created = Group.objects.get_or_create(name='common')
        instance.groups.add(common_group)