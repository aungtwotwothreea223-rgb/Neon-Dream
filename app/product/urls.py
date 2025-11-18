from django.urls import path
from . import views

app_name = 'product'

urlpatterns = [
    path('',views.products,name="all-products"),
    path('cartview/<str:ost>',views.cartview,name="cart_view"),
    path('checkout/<str:ost>',views.checkOut,name="check_out"),
    path('myorder/',views.myorder,name="my_order"),
]