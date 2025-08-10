from django.urls import path
from . import views

urlpatterns = [
     path('', views.default_chat_redirect, name='default_chat'),
    path('<str:username>/', views.chat_view, name='chat'),
]
