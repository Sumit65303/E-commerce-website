from django.shortcuts import render, get_object_or_404, redirect
# Create your views here.
from .models import Product, UserInfo
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .forms import LoginForm

def product_list(request):
    products = Product.objects.all()
    cart = request.session.get('cart', {})
    cart_count = sum(cart.values())
    return render(request, 'templates/home.html', {"products": products, "cart_count": cart_count});

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart = request.session.get('cart', {})

    product_id = str(product_id)
    print(product_id,"==================dd")
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('product_list')   # home = product_list

def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for pid, qty in cart.items():
        try:
            product = Product.objects.get(id=pid)
            subtotal = product.price * qty
            total += subtotal

            items.append({
                'id': pid,  # Add product ID
                'name': product.name,
                'price': str(product.price),
                'qty': qty,
                'subtotal': str(subtotal),
                'image': product.image.url if product.image else ''
            })
        except Product.DoesNotExist:
            # Remove invalid product from cart
            if pid in cart:
                del cart[pid]
                request.session['cart'] = cart
                request.session.modified = True

    return render(request, 'templates/cart_details.html', {
        'items': items,
        'total': str(total) if total else '0.00'
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    print("==================",product.image)
    return render(request, 'templates/product.html', {'product': product})

# views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib import messages
import re

@csrf_exempt
def register_view(request):
    if request.method == 'POST':
        # Get form data
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        phone_number = request.POST.get('phone_number', '').strip()
        address = request.POST.get('address', '').strip()
        
        # Basic validation
        errors = []
        
        # Check if username already exists
        if User.objects.filter(username=username).exists():
            errors.append('Username already exists. Please choose a different one.')
        
        # Check if email already exists
        if User.objects.filter(email=email).exists():
            errors.append('Email address is already registered.')
        
       
        
        
        # Check password match
        if password1 != password2:
            errors.append('Passwords do not match.')
        
       
       
        
        # Validate phone number (10 digits)
      
        # Check required fields
        if not all([username, email, password1, password2, phone_number, address]):
            errors.append('All required fields must be filled.')
        
        # If there are errors, show them
        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'register.html')
        
        try:
            # Create User
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )
            
            # Create UserInfo
            print("==========d==",user)
            user_info = UserInfo.objects.create(
                user=user,
                phone_number=phone_number,
                address=address
            )
            print("=======sds===d==",user_info)
            
            # Log the user in
            login(request, user)
            
            # Add success message
            messages.success(request, f'Account created successfully! Welcome, {username}!')
            
            # Redirect to home page
            return redirect('product_list')
            
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return render(request, 'register.html')
    
    # GET request - show empty form
    return render(request, 'register.html')

@csrf_exempt
def user_login(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("product_list")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


def user_logout(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
def my_account(request):
    return render(request, "my_account.html")



@require_POST
@csrf_exempt
def update_cart_item(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    
    try:
        quantity = int(request.POST.get('quantity', 1))
        if product_id in cart:
            cart[product_id] = quantity
            request.session['cart'] = cart
            request.session.modified = True
            return JsonResponse({'success': True})
    except:
        pass
    
    return JsonResponse({'success': False})

@require_POST
@csrf_exempt
def remove_cart_item(request, product_id):
    cart = request.session.get('cart', {})
    product_id = str(product_id)
    
    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
        request.session.modified = True
        return JsonResponse({'success': True})
    
    return JsonResponse({'success': False})

@require_POST
@csrf_exempt
def clear_cart(request):
    request.session['cart'] = {}
    request.session.modified = True
    return JsonResponse({'success': True})