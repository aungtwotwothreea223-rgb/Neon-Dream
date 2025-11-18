from django.shortcuts import redirect, render
from .forms import UserRegisterationForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = UserRegisterationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request,f'Warnly Welcome {username}')
            return redirect('all_cats')
    else:
        form = UserRegisterationForm()
    
    return render(request, 'user/register.html', {'form': form})