from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import *
<<<<<<< HEAD

=======
from store.models import Customer
>>>>>>> 2b19d062671882532e1e1ddbab0cf9dc094af088
# Create your views here.

from store.models import Product
def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(
                request, username=cd['Username'], password=cd['Password'])
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return redirect("logged")
                else:
                    return redirect("deactivated")
            else:
                return HttpResponse('Invalid login')
    else:
        form = LoginForm()
    context = {'form': form}
    return render(request, 'account/login.html', context)


def logged_in(request):
    return render(request, "account/logged_insuccess.html")


def deactivated(request):
    return render(request, "account/account_deactivated.html")


@login_required
def dashboard(request):
    user=Product.profile
   
    return render(request, './account/dashboard.html')

def register(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        if user_form.is_valid():
    # Create a new user object but avoid saving it yet
            new_user = user_form.save(commit=False)
            customer = user_form.save(commit=False)
# Set the chosen password
            new_user.set_password(
            user_form.cleaned_data['password'])
# Save the User object
            new_user.save()
<<<<<<< HEAD
    
            Profile.objects.create(user=new_user)
=======
            Profile.objects.create(user=new_user)
            Customer.objects.create(user=new_user)
>>>>>>> 2b19d062671882532e1e1ddbab0cf9dc094af088
            return render(request,
              'account/register_done.html',
              {'new_user': new_user, 'customer':customer  })

    else:
        user_form = UserRegistrationForm()
    return render(request,
              'account/register.html',
              {'user_form': user_form})

@login_required
def edit(request):

    profile= Profile.objects.all()
    if request.method == 'POST':
        user_form = UserEditForm(instance=request.user,data=request.POST)
        profile_form = ProfileEditForm(instance=request.user.profile,data=request.POST,files=request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated '\
            'successfully')
            return redirect("dashboard")
        else:
            messages.error(request, 'Error updating your profile')
    else:
            user_form = UserEditForm(instance=request.user)
            profile_form = ProfileEditForm(instance=request.user.profile)
    return render(request,'account/edit.html',{'user_form': user_form,'profile_form': profile_form})