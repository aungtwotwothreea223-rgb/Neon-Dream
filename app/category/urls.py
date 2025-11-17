from django.urls import path
from .views import *

urlpatterns = [
    path('', cats, name='all_cats'),
    path('subs/', subs, name='all_subs'),
    path('subs/create/', create, name='create_sub'),
    path('create/', create_cat, name='create_cat'),
]