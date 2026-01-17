from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart-details/', views.cart_view, name='cart-details'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('register/', views.register_view, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('update-cart/<int:product_id>/', views.update_cart_item, name='update_cart_item'),
    path('remove-from-cart/<int:product_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('clear-cart/', views.clear_cart, name='clear_cart'),
]
