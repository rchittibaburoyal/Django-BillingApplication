from django.urls import path
from .views import *

urlpatterns = [
    path('products/add/', ProductsAddView.as_view(), name='addproduct'),

    path('products/', ProductsListView.as_view(), name='products'),

    path('products/delete/<int:id>/', ProductDeleteView.as_view(), name='deleteproduct'),

    path('products/update/<int:id>/', ProductUpdateView.as_view(), name='updateproduct'),

    
]
