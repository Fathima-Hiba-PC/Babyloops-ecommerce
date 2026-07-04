from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path(
        'collections/',
        views.collections,
        name='collections'
    ),

    path(
        'dresses/',
        views.dresses,
        name='dresses'
    ),

    path(
        'shoes/',
        views.shoes,
        name='shoes'
    ),

    path(
        'headbands/',
        views.headbands,
        name='headbands'
    ),

    path(
        'contact/',
        views.contact,
        name='contact'
    ),

    path(
        'product/<int:id>/',
        views.product_detail,
        name='product_detail'
    ),

path(
    'add-to-cart/<int:id>/',
    views.add_to_cart,
    name='add_to_cart'
),

path(
    'cart/',
    views.cart,
    name='cart'
),


path(
    'login/',
    views.login_page,
    name='login'
),
path(
    'address/',
    views.address_page,
    name='address'
),

path(
    'payment/',
    views.payment_page,
    name='payment'
),

path(
    'order-success/',
    views.order_success,
    name='order_success'
),
path(
    'remove-cart-item/<int:id>/',
    views.remove_cart_item,
    name='remove_cart_item'
),
path(
    'decrease-quantity/<int:id>/',
    views.decrease_quantity,
    name='decrease_quantity'
),


path('wishlist/', views.wishlist, name='wishlist'),
path('add_to_wishlist/<int:id>/', views.add_to_wishlist, name='add_to_wishlist'),
path(
    'register/',
    views.register_page,
    name='register'
),

path(
    'otp/',
    views.otp_page,
    name='otp'
),
path(
    'logout/',
    views.logout_page,
    name='logout'
),
path(
    'search/',
    views.search_page,
    name='search'
),
]