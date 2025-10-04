from django.urls import path
from . import views

urlpatterns = [
    path('', views.chatbot, name='chatbot') #3 Arguments - 1. specify the path I'm trying to create(Home page) 2. Render 'chatbot' from views.py  3. naming the url chatbot
]