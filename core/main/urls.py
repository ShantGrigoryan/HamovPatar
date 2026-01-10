from django.urls import path , re_path
from . import views

urlpatterns =[
    path('' , views.index),
    path('home', views.home),
    re_path(r'^.*$', views.catch_all),
]
