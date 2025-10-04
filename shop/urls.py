from django.urls import path
from . import views

urlpatterns = [
    path('', views.shop_view, name='shop'),
    path('create-checkout-session/', views.create_checkout_session, name='create_checkout'),
    path('delete-order/<int:order_id>/', views.delete_order, name='delete_order'),
    path('success/', views.payment_success, name='success'),
    path('cancel/', views.payment_cancel, name='cancel'),
]
