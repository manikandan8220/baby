from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    path('search/', views.search_redirect_view, name='search_redirect'),
    path('about/', views.about_view, name='about'),
    path('products/', views.products_view, name='products'),
    path('offers/', views.offers_view, name='offers'),
    path('contact/', views.contact_view, name='contact'),


    path('pampers/', views.pampers_view, name='pampers'),
    path('boy-fashion/', views.boy_fashion_view, name='boy_fashion'),
    path('girl-fashion/', views.girl_fashion_view, name='girl_fashion'),
    path('shop/', views.shop_view, name='shop'),
    path('stroller/', views.stroller_view, name='stroller'),
    path('bottle/', views.bottle_view, name='bottle'),

   # cart
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart'),
    path('delete-cart-item/<int:item_id>/', views.delete_cart_item, name='delete_cart_item'),
    path('buy-now/<int:product_id>/', views.buy_now, name='buy_now'),


    path('checkout/', views.checkout_view, name='checkout'),
    path('payment-success/', views.payment_success_view, name='payment_success'),
]