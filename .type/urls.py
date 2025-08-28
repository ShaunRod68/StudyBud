from django.urls import path
from . import views

urlpatterns = [
    path('type/',views.typeHome,name='typehome')
]