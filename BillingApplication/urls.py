from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('inventory/', include('Inventory.urls')),
    #path('orders/', include('OrderManagement.urls')),
    #path('', include('authentication.urls')),
]
