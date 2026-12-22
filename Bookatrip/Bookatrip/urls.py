"""
URL configuration for Bookatrip project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from travelreservations.views import home
from travelreservations import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name ='home'),
    path('about/',views.about,name='about'),
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('user_home/',views.user_home,name='user_home'),
    path('user_logout/',views.user_logout,name='user_logout'),
    path('profile/',views.profile,name='profile'),
    path('admin_home/',views.admin_home,name='admin_home'),
    path('categorytour/',views.categorytour,name='categorytour'),
    path('category_register/',views.category_register,name='category_register'),
    path('register_a/',views.register_a,name='register_a'),
    path('tour_list/',views.tour_list,name='tour_list'),
    path('touredit/',views.touredit,name='touredit'),
    path('tourdelete/<int:id>/',views.tourdelete,name='tourdelete'),
    path('tourlist/',views.tourlist,name='tourlist'),
]
