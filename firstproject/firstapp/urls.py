from django.urls import path
from . import views

urlpatterns = [
  path('function', views.hello_world, name='hello_world'),
  path('class', views.HelloEthioia.as_view(), name='hello_ethioia'),
  path('home', views.home),
]