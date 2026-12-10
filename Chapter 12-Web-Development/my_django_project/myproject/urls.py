from django.contrib import admin
from django.urls import path
from myapp import views # Import your views from myapp

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'), # This maps the home page to your view
]