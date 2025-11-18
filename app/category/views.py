from django.shortcuts import render, redirect
from .models import Category, SubCategory
from .forms import CatForm, SubCatForm
from django.contrib.auth.decorators import login_required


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

@login_required
def create(request):
    if request.method == 'POST':
        form = SubCatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('all_subs')
        
    else:
        form = SubCatForm()
    return render(request, 'category/create.html', {'form': form})

@login_required
def create_cat(request):
    if request.method == 'POST':
        form = CatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('all_cats')
    else:
        form = CatForm()
    return render(request, 'category/create_cat.html', {'form': form})

@login_required
def delete_cat(request, id):
    cat = Category.objects.get(pk=id)
    cat.delete()
    return redirect('all_cats') 

@login_required
def delete_sub(request, id):
    subcat = SubCategory.objects.get(pk=id)
    subcat.delete()
    return redirect('all_subs')

@login_required
def edit_cat(request, id): 
    cat = Category.objects.get(pk=id)
    if request.method == 'POST':
        form = CatForm(request.POST, request.FILES, instance=cat)
        if form.is_valid():
            form.save()
            return redirect('all_cats')
    else:
        form = CatForm(instance=cat)
    return render(request, 'category/edit_cat.html', {'form': form})

@login_required
def edit_sub(request, id):
    subcat = SubCategory.objects.get(pk=id)
    if request.method == 'POST':
        form = SubCatForm(request.POST, request.FILES, instance=subcat)
        if form.is_valid():
            form.save()
            return redirect('all_subs')
    else:
        form = SubCatForm(instance=subcat)
    return render(request, 'category/edit_sub.html', {'form': form})