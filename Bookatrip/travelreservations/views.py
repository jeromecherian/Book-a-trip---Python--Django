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

from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate

def login(request):
    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check Superuser Login
        admin = authenticate(username=username, password=password)

        if admin is not None and admin.is_superuser:
           
            return redirect('admin_home')

        # Check Customer Login
        BT = Customer.objects.filter(
            username=username,
            password=password
        ).first()

        if BT is not None:
            request.session['Customer_id'] = BT.id
            return redirect('user_home')

        messages.warning(request, 'Invalid username or password')
        return redirect('login')

    return render(request, 'login.html')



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

def admin_home(request):
    return render(request,'admin_panel/home.html')

def categorytour(request):
    return render(request,'admin_panel/category_tour.html')


def category_register(request):
    if request.method=="POST":
        obj = TourCategory()
        obj.name =request.POST["name"]
        obj.description=request.POST["description"]
        obj.save()
        return redirect ("categorytour")
    return render(request,'register.html')


def register_a(request):
    if request.method=="POST":
        obj = Tour()
        obj.name=request.POST["name"]
        obj.description=request.POST["description"]
        obj.place=request.POST["place"]
        obj.date=request.POST["date"]
        obj.price =request.POST["price"]
        obj.available_seats=request.POST["available_seats"]
        obj.category=TourCategory.objects.get(id=request.POST.get("category"))
        obj.save()
        return redirect("register_a")
    categories=TourCategory.objects.all()
    return render(request,'admin_panel/tour.html',{'categories':categories})


def tour_list(request):
    tr= Tour.objects.all()
    return render(request,'admin_panel/tour_list.html',{"tour":tr})

    
def touredit(request,id):
    pass

def tourdelete(request,id):
    tr = Tour.objects.get(id=id)
    tr.delete()
    return redirect("tour_list")

def tourlist(request):
    return render(request,"user/tourlist.html")
    