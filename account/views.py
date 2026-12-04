from django.shortcuts import render, redirect
from .forms import RegistrationForm
from django.contrib import auth,messages
from django.contrib.auth.decorators import login_required
from order.models import Order

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():

            user=form.save(commit=False)

            password=form.cleaned_data['password']

            user.set_password(password)
            
            user.save()

            return redirect('signin')
    else:
        form=RegistrationForm()
    
    context= {'form':form}

    return render(request,'register.html',context)
            

def signin(request):
    if request.method =='POST':
        email=request.POST['email']
        password=request.POST['password']
        user=auth.authenticate(email=email,password=password)
        if user is not None:
            auth.login(request,user)
            return redirect("home")
        else:
            return redirect("signin")
    return render(request,'signin.html')

@login_required
def logout(request):
    auth.logout(request)
    return redirect("signin")

