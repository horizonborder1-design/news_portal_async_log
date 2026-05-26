from django.contrib import admin
from .models import Post, Category, Subscription

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'post_type', 'category', 'created_at')
    list_filter = ('post_type', 'category', 'created_at')
    search_fields = ('title', 'text')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'category')