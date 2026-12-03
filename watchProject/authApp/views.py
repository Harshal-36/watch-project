from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import CustomUserCreationForm
from django.contrib.auth.models import User
from random import randint
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings

# Create your views here.

def login_view(request):
   if request.method == 'POST':
       username = request.POST.get('username', '').strip()
       password = request.POST.get('password', '')
       user=authenticate(request,username=username,password=password)
       if user is not None:
           if user.is_staff:
               login(request,user)
               return redirect('dashboard')
           else:
               login(request,user)
               messages.success(request,'Login Successful')
               return redirect('home')
       else:
           messages.error(request, 'Invalid username or password!')
           return redirect('login')

   template_name = "authApp/login.html"
   context = {}
   return render(request, template_name, context)

def register_view(request):
    form = CustomUserCreationForm()
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please sign in.")
            return redirect('login')
    template_name = "authApp/register.html"
    context = {'form': form}
    return render(request, template_name, context)

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')

def forget_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        enter_otp=request.POST.get('otp')
        if email:
            user=User.objects.filter(email=email).first()
            if user:
                otp=str(randint(1000,9999))
                request.session['reset_otp']=otp
                request.session['reset_user_id']=user.id
                send_mail(
                    "Reset Password",
                    f"Your otp is {otp}",
                    settings.DEFAULT_FROM_EMAIL,
                    [user.email],
                    fail_silently=False,
                )
                success = "OTP has been sent successfully"
                return render(request, 'authApp/forget_password.html',{'show_otp':True,'success':success})
            else:
                error = "Enter a valid email address"
                return render(request, 'authApp/forget_password.html',{'error':error})
        elif enter_otp:
            if enter_otp == request.session.get('reset_otp'):
                return redirect("confirm_password")
            else:
                error = "Enter a valid otp"
                return render(request, 'authApp/forget_password.html',{'show_otp':True,'error':error})

    return render(request, 'authApp/forget_password.html')

def confirm_password_view(request):
    uid = request.session.get("reset_user_id")
    if uid is None:
        messages.error(request, "Please verify your email with an OTP first.")
        return redirect("forget")
    if request.method == 'POST':
        password1 = request.POST.get("password1", "")
        password2 = request.POST.get("password2", "")
        if password1 and password1 == password2:
            userobj = User.objects.get(id=uid)
            userobj.set_password(password1)
            userobj.save()
            request.session.pop("reset_otp", None)
            request.session.pop("reset_user_id", None)
            messages.success(request, "Your password has been updated successfully!")
            return redirect("login")

        else:
            messages.error(request, "Passwords do not match")
            return redirect("confirm_password")
    return render(request, 'authApp/confirm_password.html')







