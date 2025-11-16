from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from .forms import*
from django.contrib.auth import authenticate,login,logout
import json
from django.http import JsonResponse

# Create your views here.

def Home(request):
    products=Products.objects.filter(trending=1)
    return render(request, 'App/home.html',{"products":products})
'''
def AddToCart(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data=json.load(request)
            
          #  print(data['product_qty'])
           # print(data['pid'])
           # print(request.user.id)
            product_qty=data['product_qty']
            product_id=data['pid']
            product_status=Products.objects.get(id=product_id)
            if product_status:
                if Cart.objects.filter(user=request.user.id,product_id=product_id):
                    return JsonResponse({'status':'Product Already Added'},status=200)
                else:
                    if product_status.quantity >=product_qty:
                        Cart.objects.create(user=request.user,product_id=product_id,product_qty=product_qty)
                        return JsonResponse({'status':'Products Added cart'},status=200)
                    else:
                        return JsonResponse({'status':'Product Quantity is not available'},status=200)
            
        else:
            return JsonResponse({'status':'Login to Added Cart'},status=200)
    else:
        return JsonResponse({'status':'Invalid Access'},status=200)
'''
'''

def AddToCart(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        if request.user.is_authenticated:
            data = json.load(request)
            product_qty = data['product_qty']
            product_id = data['pid']

            try:
                product_obj = Products.objects.get(id=product_id)
            except Products.DoesNotExist:
                return JsonResponse({'status': 'Product not found'}, status=404)

            # Check duplicate
            if Cart.objects.filter(user=request.user, product=product_obj).exists():
                return JsonResponse({'status': 'Product Already Added'}, status=200)

            # Check stock
            if product_obj.quantity >= product_qty:
                Cart.objects.create(
                    user=request.user,
                    product=product_obj,
                    product_qty=product_qty
                )
                return JsonResponse({'status': 'Product Added to Cart'}, status=200)

            else:
                return JsonResponse({'status': 'Not enough stock'}, status=200)

        else:
            return JsonResponse({'status': 'Login required'}, status=200)

    return JsonResponse({'status': 'Invalid Access'}, status=400)
'''
def AddToCart(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        
        if not request.user.is_authenticated:
            return JsonResponse({'message': 'Login required'}, status=200)

        data = json.loads(request.body)
        product_qty = data.get('product_qty')
        product_id = data.get('pid')

        # Get product safely
        try:
            product_obj = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return JsonResponse({'message': 'Product not found'}, status=404)

        # Duplicate check
        if Cart.objects.filter(user=request.user, product=product_obj).exists():
            return JsonResponse({'message': 'Product already in cart'}, status=200)

        # Stock check
        if product_obj.quantity >= product_qty:
            Cart.objects.create(
                user=request.user,
                product=product_obj,
                product_qty=product_qty
            )
            return JsonResponse({'message': 'Product added to cart'}, status=200)
        else:
            return JsonResponse({'message': 'Not enough stock available'}, status=200)

    return JsonResponse({'message': 'Invalid Access'}, status=400)



def Login(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        messages.warning(request,"You are not logged in. Please login to continue.")
        if request.method=='POST':
            name=request.POST.get('username')
            pwd=request.POST.get('password')
            user=authenticate(request,username=name,password=pwd)
            if user is not None:
                login(request,user)
                messages.success(request,"Logged in successfully")
                return redirect('/')
            else:
                messages.error(request,"Invalid Username or Password")
                return redirect('/login')
    return render(request,"App/login.html")

def Logout(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,"Logout successfully")
    return redirect('/')
'''
def CartView(request):
    if request.user.is_authenticated:
        cart=Cart.objects.filter(user=request.user.id)
        if cart:
            total=0
            for i in cart:
                total+=i.product_qty*i.product_id.price
            return render(request,'App/cart.html',{'cart':cart,'total':total})
        else:
            messages.warning(request,"No items in the cart")
            return redirect('/')
    else:
        messages.error(request,"Please login to view your cart")
        return redirect('/login')
'''


def CartView(request):
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user)

        if cart.exists():
            total = 0
            for i in cart:
                total += i.product_qty * i.product.selling_price

            return render(request, 'App/cart.html', {
                'cart': cart,
                'total': total
            })
        else:
            messages.warning(request, "No items in the cart")
            return redirect('/')

    else:
        messages.error(request, "Please login to view your cart")
        return redirect('/login')


def RemoveCart(request,cart_id):
    cart_item=Cart.objects.get(id=cart_id)
    cart_item.delete()
    messages.success(request,"Item removed from cart successfully")
    return redirect('/cart')


def FavViewPage(request):
    if request.user.is_authenticated:
        favt=Favourite.objects.filter(user=request.user)
        if favt:
            return render(request,'App/favviewpage.html',{'favt':favt})
        else:
            messages.warning(request,"No items in the favourites")
            return redirect('/')
        
    else:
        messages.error(request, "Please login to view favourites")
        return redirect('/login')
        

def RemoveFav(request,fav_id):
    if request.user.is_authenticated:
        fav_item=Favourite.objects.get(id=fav_id)
        fav_item.delete()
        messages.success(request,"Item removed from favourites successfully")
        return redirect('/favviewpage')
    else:
        messages.error(request,"Please login to remove items from favourites")
        return redirect('/login')



'''

def Favt(request):

    if request.user.is_authenticated:
        data=json.load(request)
        product_id=data['pid']
        product_status=Products.objects.get(id=product_id)
        if product_status:
                if Favourite.objects.filter(user=request.user.id,product_id=product_id):
                    return JsonResponse({'status':'Product Already Added'},status=200)
                else:
                    Favourite.objects.create(user=request.user,product_id=product_id)
                    return JsonResponse({'status':'Products Added cart'},status=200)
        else:
            return JsonResponse({'status':'Login to Added Cart'},status=200)
    else:
        return JsonResponse({'status':'Invalid Access'},status=200)
'''
def Favt(request):

    if not request.user.is_authenticated:
        return JsonResponse({'message': 'Invalid Access'}, status=200)

    data = json.loads(request.body)
    product_id = data.get('pid')

    try:
        product_status = Products.objects.get(id=product_id)
    except Products.DoesNotExist:
        return JsonResponse({'message': 'Product not found'}, status=404)

    # Check if already added
    if Favourite.objects.filter(user=request.user, product_id=product_id).exists():
        return JsonResponse({'message': 'Product already in favourites'}, status=200)

    # Add to favourite
    Favourite.objects.create(user=request.user, product_id=product_id)
    return JsonResponse({'message': 'Product added to favourites'}, status=200)



def Register(request):
    form=CustomerForm()
    if request.method=='POST':
        form=CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Registration succefully completed.Now you can login.")
            return redirect('/login')
     
    return render(request,'App/register.html',{'form':form})


def Collections(request):
    category=Category.objects.filter(status=0)
    return render(request,'App/collections.html',{'category':category})

def CollectionsView(request,name):

    
    if(Category.objects.filter(name=name, status=0)):
        
        products=Products.objects.filter(category__name=name)
        context={

        'products':products,
        'category_name':name,

    }
        return render(request,'App/products/index.html',context) 
    else:
        messages.warning(request,"No such a Category Found")
        return redirect('collections')
    



def ProductDetails(request,category_name,product_name):
    if(Category.objects.filter(name=category_name, status=0)):
        if(Products.objects.filter(name=product_name,status=0)):
            product=Products.objects.filter(name=product_name,status=0).first()
        
            return render(request,'App/products/products_details.html',{'products':product})
        else:
            messages.error(request,"No such a Product Found")
            return redirect('collections')
    else:
        messages.error(request,"No such a category Fouund.")
        return redirect("collections")
