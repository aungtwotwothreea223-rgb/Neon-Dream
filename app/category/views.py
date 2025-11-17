from django.shortcuts import render
from .models import Category, SubCategory
from .forms import CatForm, SubCatForm


# Create your views here.
def cats(request):
    context = {
        "title": "Categories",
        "cats": Category.objects.all()
         }
    return render(request, 'category/cats.html', context=context)

def subs(request):
    cats = SubCategory.objects.all()
    return render(request, 'category/subs.html', {
        'title': "Sub_Categories",
        'cats': cats
    })

def create(request):
    form = SubCatForm()
    return render(request, 'category/create.html', {'form': form})

def create_cat(request):
    form = CatForm()
    return render(request, 'category/create_cat.html', {'form': form} )