from django.shortcuts import render, redirect
from .models import Product, Orders, OrderItems
from django.core.serializers.json import DjangoJSONEncoder
import json
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

import random
from django.shortcuts import render
from .models import Product

def products(request):
    products = Product.objects.all()

    carousel_images = random.sample(list(products), min(8, len(products)))

    context = {
        'title': 'Products',
        'products': products,
        'carousel_images': carousel_images
    }
    return render(request, 'product/index.html', context)

def cartview(request,ost):
    orderList = ost.split(',')
    products = Product.objects.filter(pk__in=orderList).values('id','name','price','image')
    product = json.dumps(list(products),cls=DjangoJSONEncoder)
    return render(request, 'product/cartview.html',{'product':product})

@login_required
def checkOut(request, ost):
    order = saveOrder(request, ost)
    saveOrderItems(request, order, ost)
    messages.success(request, 'Your order has been placed successfully!')
    return redirect("product:all-products")


def saveOrderItems(request, orderObj, ost):
    orderList = ost.split(',');
    total = 0
    for order in orderList:
        proId = order.split(":")[0]
        proCount = order.split(":")[1]
        product = Product.objects.get(pk=proId)
        total += product.price * int(proCount)

        orderItem = OrderItems()
        orderItem.name = product.name
        orderItem.price = product.price
        orderItem.image = product.image.url
        orderItem.count = proCount
        orderItem.orderId = orderObj
        orderItem.userId = request.user
        orderItem.save()
        return True

def saveOrder(request, ost):
    orderList = ost.split(',')
    total = 0
    for order in orderList:
        proId = order.split(":")[0]
        proCount = order.split(":")[1]
        product = Product.objects.get(pk=proId)
        total += product.price * int(proCount)

    order = Orders()
    order.count = len(orderList)
    order.total = total
    order.userId = request.user
    order.save()
    return order

def myorder(request):
    user = request.user
    orders = Orders.objects.filter(userId=user)
    odrs = []

    for order in orders:
        items = order.items.all()
        odrs.append({'order':order, 'items':items})

    context = {
        'title':'My Orders',
        'orders':odrs
    }
    return render(request, 'product/myorder.html', context)