
from django.shortcuts import (
    render,
    get_object_or_404,
    redirect
)

from .models import Product, Cart
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login


def home(request):

    products = Product.objects.all()

    return render(
        request,
        'home.html',
        {'products': products}
    )


def collections(request):

    return render(
        request,
        'collections.html'
    )


def dresses(request):

    products = Product.objects.filter(
        category='Dress'
    )

    return render(
        request,
        'dresses.html',
        {'products': products}
    )


def shoes(request):

    products = Product.objects.filter(
        category='Shoes'
    )

    return render(
        request,
        'shoes.html',
        {'products': products}
    )


def headbands(request):

    products = Product.objects.filter(
        category='Headband'
    )

    return render(
        request,
        'headbands.html',
        {'products': products}
    )


def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    return render(
        request,
        'product_detail.html',
        {'product': product}
    )


def contact(request):

    return render(
        request,
        'contact.html'
    )




from .models import Product, Cart


from django.shortcuts import redirect

def add_to_cart(request, id):

    # USER NOT LOGIN

    if not request.user.is_authenticated:

        return redirect('login')

    # LOGIN USER

    cart = request.session.get('cart', {})

    if str(id) in cart:

        cart[str(id)] += 1

    else:

        cart[str(id)] = 1

    request.session['cart'] = cart

    return redirect('cart')
def remove_cart_item(request, id):

    item = get_object_or_404(
        Cart,
        id=id
    )

    item.delete()

    return redirect('cart')



@property
def total_price(self):
            return (
                    self.product.price *
                    self.quantity
            )


def __str__(self):
    return self.product.name








from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def login_page(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        # CHECK USER
        user = authenticate(
            request,
            username=username,
            password=password
        )

        # LOGIN SUCCESS
        if user is not None:

            login(request, user)

            return redirect('address')

        # INVALID LOGIN
        else:

            return render(
                request,
                'login.html',
                {
                    'error':
                    '⚠ Invalid Username or Password'
                }
            )

    return render(request, 'login.html')




@login_required
def address_page(request):

    return render(
        request,
        'address.html'
    )



@login_required
def order_success(request):

    return render(
        request,
        'order_success.html'
    )
from .models import Cart

def payment_page(request):

    cart_items = Cart.objects.all()

    total = 0

    for item in cart_items:

        total += (
            item.product.price *
            item.quantity
        )

    return render(

        request,

        'payment.html',

        {

            'cart_items': cart_items,

            'total': total

        }

    )




def decrease_quantity(request, id):

        item = get_object_or_404(
            Cart,
            id=id
        )

        if item.quantity > 1:

            item.quantity -= 1

            item.save()

        else:

            item.delete()

        return redirect('cart')

from django.shortcuts import render
from .models import Product


def cart(request):

    cart = request.session.get('cart', {})

    cart_items = []

    total = 0

    for key, quantity in cart.items():

        product = Product.objects.get(id=key)

        item_total = product.price * quantity

        total += item_total

        cart_items.append({

            'product': product,

            'quantity': quantity,

            'total_price': item_total,

        })

    return render(

        request,

        'cart.html',

        {

            'cart_items': cart_items,

            'total': total

        }

    )


from django.shortcuts import render

def order_success(request):

    cart = request.session.get('cart', [])

    total = 0

    for item in cart:

        total += int(item['price']) * int(item['quantity'])

    return render(request,
                  'order_success.html',
                  {'total': total})
wishlist_items = []

def add_to_wishlist(request, id):

    wishlist = request.session.get('wishlist', [])

    # ADD PRODUCT

    if id not in wishlist:

        wishlist.append(id)

    # REMOVE PRODUCT

    else:

        wishlist.remove(id)

    request.session['wishlist'] = wishlist

    return redirect(request.META.get('HTTP_REFERER'))


from .models import Product

def wishlist(request):

    wishlist = request.session.get('wishlist', [])

    wishlist_items = Product.objects.filter(id__in=wishlist)

    return render(

        request,

        'wishlist.html',

        {

            'wishlist_items': wishlist_items

        }

    )

import random

from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.core.mail import send_mail


# REGISTER PAGE

import random

from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.core.mail import send_mail


# REGISTER PAGE

import random

from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login

from django.core.mail import send_mail


# REGISTER PAGE

def register_page(request):

    if request.method == 'POST':

        username = request.POST['username']

        email = request.POST['email']

        password = request.POST['password']

        # USERNAME CHECK

        if User.objects.filter(username=username).exists():

            return render(
                request,
                'register.html',
                {
                    'error':
                    '⚠ Username already exists'
                }
            )

        # GENERATE OTP

        otp = str(random.randint(100000, 999999))

        # SAVE SESSION

        request.session['username'] = username

        request.session['email'] = email

        request.session['password'] = password

        request.session['otp'] = otp

        # SEND EMAIL

        send_mail(
            'BabyLoops OTP',
            f'Your OTP is: {otp}',
            'yourgmail@gmail.com',
            [email],
            fail_silently=False,
        )

        return redirect('otp')

    return render(request, 'register.html')


# OTP PAGE

def otp_page(request):

    if request.method == 'POST':

        entered_otp = request.POST['otp']

        real_otp = request.session.get('otp')

        # CORRECT OTP

        if entered_otp == real_otp:

            # CREATE USER

            User.objects.create_user(

                username=request.session['username'],

                email=request.session['email'],

                password=request.session['password']

            )

            # GO LOGIN PAGE

            return redirect('login')

        # WRONG OTP

        else:

            return render(
                request,
                'otp.html',
                {
                    'error':
                    '⚠ Invalid OTP'
                }
            )

    return render(request, 'otp.html')


# LOGIN PAGE

def login_page(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        # CHECK LOGIN

        user = authenticate(

            request,

            username=username,

            password=password

        )

        # LOGIN SUCCESS

        if user is not None:

            login(request, user)

            return redirect('address')

        # LOGIN FAILED

        else:

            return render(

                request,

                'login.html',

                {

                    'error':

                    '⚠ Invalid Username or Password'

                }

            )

    return render(request, 'login.html')


from django.contrib.auth import logout
def logout_page(request):

    logout(request)

    return redirect('login')

from django.shortcuts import redirect

def search_page(request):

    query = request.GET.get('q')

    if query:

        query = query.lower()

        # DRESSES

        if 'dress' in query:

            return redirect('dresses')

        # SHOES

        elif 'shoe' in query:

            return redirect('shoes')

        # HEADBANDS

        elif 'headband' in query:

            return redirect('headbands')

    return redirect('home')