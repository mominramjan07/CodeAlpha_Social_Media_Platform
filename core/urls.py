from django.urls import path
from . import views
app_name='core'
urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('create-post/', views.create_post, name='create_post'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('like-toggle/<int:post_id>/', views.like_toggle, name='like_toggle'),
    path('follow-toggle/<str:username>/', views.follow_toggle, name='follow_toggle'),
    path('add-comment/<int:post_id>/', views.add_comment, name='add_comment'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),

    
]
