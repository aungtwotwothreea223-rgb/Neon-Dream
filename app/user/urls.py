from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views 


urlpatterns = [
    path('register/',register, name='user_register'),
    path('login/',auth_views.LoginView.as_view(template_name='user/login.html'), name='user_login'),
    path('logout/',auth_views.LogoutView.as_view(template_name='user/logout.html'), name='user_logout'),
]