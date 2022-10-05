import imp
from django.shortcuts import render
from .forms import *
# Create your views here.
def register(request):
    if request.method == 'POST':
        user_form = UserregistrationForm(request.POST)
        if user_form.is_valid():
# Create a new user object but avoid saving it yet
            new_user = user_form.save(commit=False)
# Set the chosen password
            new_user.set_password(
            user_form.cleaned_data['password'])
# Save the User object
            new_user.save()
            return render(request,'registered.html',{'new_user': new_user})
    else:
        user_form = UserregistrationForm()
    return render(request,'register.html',{'user_form': user_form})
from django.contrib.auth.decorators import login_required
@login_required
def dashboard(request):
    return render(request,'account/dashboard.html',{'section': 'dashboard'})