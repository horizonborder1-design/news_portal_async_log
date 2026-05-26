from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.views import View
from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.models import Group
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Post, Category, Subscription
from .forms import PostForm
from .filters import PostFilter


class PostListView(ListView):
    model = Post
    template_name = 'post_list.html'
    context_object_name = 'posts'
    paginate_by = 10
    ordering = '-created_at'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['subscribed_categories'] = self.request.user.subscriptions.values_list('category_id', flat=True)
        return context


class PostSearchView(ListView):
    model = Post
    template_name = 'post_search.html'
    context_object_name = 'posts'

    def get_queryset(self):
        qs = super().get_queryset()
        self.filterset = PostFilter(self.request.GET, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.filterset
        return context



class PostFormMixin(LoginRequiredMixin):
    model = Post
    form_class = PostForm
    template_name = 'post_form.html'

    def form_valid(self, form):
        instance = form.save(commit=False)
        instance.author = self.request.user
        instance.post_type = self.post_type  # Берётся из дочернего класса
        return super().form_valid(form)



class NewsCreateView(PostFormMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'news.add_post'
    post_type = Post.NEWS
    success_url = reverse_lazy('news_list')

class ArticleCreateView(PostFormMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'news.add_post'
    post_type = Post.ARTICLE
    success_url = reverse_lazy('news_list')



class NewsUpdateView(PostFormMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'news.change_post'
    post_type = Post.NEWS
    success_url = reverse_lazy('news_list')

class ArticleUpdateView(PostFormMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'news.change_post'
    post_type = Post.ARTICLE
    success_url = reverse_lazy('news_list')



class NewsDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'news.delete_post'
    model = Post
    template_name = 'post_confirm_delete.html'
    success_url = reverse_lazy('news_list')

class ArticleDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'news.delete_post'
    model = Post
    template_name = 'post_confirm_delete.html'
    success_url = reverse_lazy('news_list')



class BecomeAuthorView(View):
    def get(self, request):
        user = request.user
        if user.groups.filter(name='common').exists() and not user.groups.filter(name='authors').exists():
            authors_group = Group.objects.get(name='authors')
            user.groups.add(authors_group)
            messages.success(request, "Вы успешно стали автором! Теперь вы можете публиковать новости.")
        return redirect('news_list')



@login_required
def toggle_subscription(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    sub, created = Subscription.objects.get_or_create(user=request.user, category=category)
    if not created:
        sub.delete()
    return redirect('news_list')