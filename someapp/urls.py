from django.urls import path
from . import views

urlpatterns = [
    path('', views.calculator_view, name='calculator'),  
    path('clear/', views.clear_history, name='clear_history'),
]