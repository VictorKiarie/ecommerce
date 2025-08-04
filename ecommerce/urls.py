
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('ad-min/', admin.site.urls),
    path('', include('ecommerceapp.urls')),
]
