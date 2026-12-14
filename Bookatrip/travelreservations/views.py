from django.shortcuts import render, redirect
from .models import *
from django . contrib import messages

def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def register(request):
    if request.method == "POST":
        username = request.POST["username"]

        if Customer.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "Username already exists."})

        obj=Customer()
        obj.name=request.POST["name"]
        obj.address=request.POST["address"]
        obj.email=request.POST["email"]
        obj.phonenumber=request.POST["phonenumber"]
        obj.username=request.POST["username"]
        obj.password=request.POST["password"]
        obj.save()
        return redirect("home")
    return render(request, 'register.html')

def login(request):
    if request.method == "POST":
      username = request.POST.get('username')
      password = request.POST.get('password')
       
      try:
          BT = Customer.objects.filter(username=username, password=password).first()

          if BT is None:
                raise Customer.DoesNotExist
          
          request.session['Customer_id'] = BT.id

          return redirect('user_home')

      except Customer.DoesNotExist:
         messages.warning(request,'Invalid username or password')
         return redirect('login')

    return render(request,'login.html')



def user_home(request):
    customer = Customer.objects.filter(id=request.session.get("Customer_id")).first()
    if not customer:
        return redirect('login')
    return render(request, "user/home.html", {'customer': customer})

def user_logout(request):
    request.session.flush()
    return redirect('login')

def profile(request):
    customer = Customer.objects.filter(id=request.session.get("Customer_id")).first()
    if not customer:
        return redirect('login')
    return render(request, "user/profile.html", {'customer': customer})    
   

  