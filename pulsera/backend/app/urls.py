from django.urls import path
from .views import index, formulario

urlpatterns = [
    path('', index),
    path('formulario/', formulario),
]