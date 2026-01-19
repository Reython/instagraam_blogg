from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('add-post/', views.add_post_view, name='add_post'),
    path('filter/', views.filter_author_view, name='filter_author'),
    path('comment/<int:post_id>/', views.add_comment_view, name='add_comment'),
]
