from django.urls import path
from .views import (
    PostListView, PostSearchView,
    NewsCreateView, NewsUpdateView, NewsDeleteView,
    ArticleCreateView, ArticleUpdateView, ArticleDeleteView,
    BecomeAuthorView,toggle_subscription,
)

urlpatterns = [
    path('', PostListView.as_view(), name='news_list'),
    path('search/', PostSearchView.as_view(), name='news_search'),
    
    # Новости
    path('create/', NewsCreateView.as_view(), name='news_create'),
    path('<int:pk>/edit/', NewsUpdateView.as_view(), name='news_edit'),
    path('<int:pk>/delete/', NewsDeleteView.as_view(), name='news_delete'),
    
    # Статьи
    path('articles/create/', ArticleCreateView.as_view(), name='article_create'),
    path('articles/<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_edit'),
    path('articles/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    
    # Стать автором
    path('become-author/', BecomeAuthorView.as_view(), name='become_author'),

    path('subscribe/<int:category_id>/', toggle_subscription, name='toggle_subscription'),
]