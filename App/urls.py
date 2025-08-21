"""
URL configuration for AmazonProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from .views import *

urlpatterns = [
    
    path('',Home, name='home'),
    #path('home/',Home, name='home'),
    path('register/',Register, name='register'),
    path('collections/',Collections, name='collections'),
    path('collections/<str:name>',CollectionsView, name='collectionsView'),
    path('collections/<str:category_name>/<str:product_name>',ProductDetails, name='product_details'),
    path('login/',Login,name='login'),
    path('logout/',Logout,name='logout'),
    path('addtocart/',AddToCart,name='addtocart'),
    path('cart/',CartView,name='cart'),
    path('remove_cart/<str:cart_id>',RemoveCart,name='remove_cart'),
    path('favt/',Favt,name='favt'),
    path('favviewpage/',FavViewPage,name='favviewpage'),
    path('removefav/<str:fav_id>',RemoveFav,name='removefav'),
]
