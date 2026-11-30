from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('services/', views.services, name='services'),

    path('packages/', views.packages, name='packages'),

    path('destinations/', views.destinations, name='destinations'),

    path('about/', views.about, name='about'),

    path('booking/', views.create_booking, name='create_booking'),

]