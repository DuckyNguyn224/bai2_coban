from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import TemplateView, DetailView, ListView

from .models import Team, Post, Comment

# Create your views here.
class IndexView(TemplateView):
    template_name = "index.html"

# BỔ SUNG: CategoryView để hiển thị danh sách bài viết
class CategoryView(ListView):
    model = Post
    template_name = 'category.html'
    context_object_name = 'object_list'

class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['team_members'] = Team.objects.all()
        return context

class SinglePostView(DetailView):
    """View để xem chi tiết bài viết."""
    model = Post
    template_name = 'single-post.html'
    context_object_name = 'post'

class ContactView(TemplateView):
    template_name = 'contact.html'
