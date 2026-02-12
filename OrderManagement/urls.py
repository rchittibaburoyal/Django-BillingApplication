from django.urls import path
from .views import *

urlpatterns = [
    # Customers
    path('all/customers/', CustomerList, name='customers'),
    path('add/customers/', CustomerAdd, name='addcustomer'),
    path('update/customer/<int:id>/', CustomerUpdate, name='updatecustomer'),
    path('delete/customer/<int:id>/', CustomerDelete, name='deletecustomer'),

    # Orders
    path('orders/', OrdersList, name='orders'),
    path('add/orders/', OrdersAdd, name='addorder'),
    path('delete/order/<int:id>/', OrdersDelete, name='deleteorder'),
    path('update/order/<int:id>/', OrdersUpdate, name='updateorder'),
]
