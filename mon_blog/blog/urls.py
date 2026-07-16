from django.urls import path
from . import views  # This is perfect HERE, because blog has a views.py

urlpatterns = [
    path('', views.home, name='blog-home'),
]