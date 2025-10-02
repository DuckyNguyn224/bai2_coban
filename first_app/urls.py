from django.urls import path
from . import views

app_name = 'first_app'

urlpatterns = [
    # Index View (Trang chủ của app)
    path('', views.IndexView.as_view(), name='index'),

    # === Team/Member Views ===
    path('about/', views.AboutView.as_view(), name='about'),

    # === Post/Category Views ===
    path('category/', views.CategoryView.as_view(), name='category'),
    # View chi tiết bài viết
    path('single-post/<int:pk>/', views.SinglePostView.as_view(), name='single-post'),

    path('contact/', views.ContactView.as_view(), name='contact'),
]
