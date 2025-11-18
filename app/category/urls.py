from django.urls import path
from .views import *

urlpatterns = [
    path('', cats, name='all_cats'),
    path('subs/', subs, name='all_subs'),
    path('subs/create/', create, name='create_sub'),
    path('create/', create_cat, name='create_cat'),
    path('delete/<int:id>/', delete_cat, name='delete_cat'),
    path('subs/delete/<int:id>/', delete_sub, name='delete_sub'),
    path('edit/<int:id>/', edit_cat, name='edit_cat'),
    path('subs/edit/<int:id>/', edit_sub, name='edit_sub'),
]