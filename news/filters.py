import django_filters
from django import forms
from .models import Post

class PostFilter(django_filters.FilterSet):
    created_at = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='gt',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = Post
        fields = {
            'title': ['icontains'],
            'author__username': ['icontains'],
        }