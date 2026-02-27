from django.urls import path
from . import views
urlpatterns=[
    path('',views.home,name='home'),
    path('<str:room>/',views.room,name='room'),
    path('checkaction',views.checkaction,name='checkaction'),
    path('send',views.send,name='send'),
    path('getMessages/<str:room>/',views.getMessages,name='getMessages'),
]