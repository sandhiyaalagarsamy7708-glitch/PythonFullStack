#app -> urls.py
from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('', views.listdata, name='listdata'),
    path('add/', views.add, name='add'),
    path('addsave/', views.addsave, name='addsave'),
    path('edit/<str:bookid>/', views.edit, name='edit'),
    path('delete/<str:bookid>/', views.delete, name='delete'),
]
