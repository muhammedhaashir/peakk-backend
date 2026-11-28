"""
URL configuration for travelproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from .views import *

urlpatterns = [
    path('',loginview.as_view(),name='login'),
    path('adddestination',adddestination.as_view(),name='adddestination'),
    path('destination',viewdestination.as_view(),name='destination'),
    path('addhotel',addhotel.as_view(),name='addhotel'),
    path('hotel',viewhotel.as_view(),name='hotel'),
    path('addtourism',addtourism.as_view(),name='addtourism'),
    path('tourism',viewtourism.as_view(),name='tourism'),
    path('user',viewuser.as_view(),name='user'),
    path('booking',viewbooking.as_view(),name='booking'),
    path('addreview',addreview.as_view(),name='addreview'),
    path('review',viewreview.as_view(),name='review'),
    path('addevent',addevent.as_view(),name='addevent'),
    path('addevent', addevent.as_view(), name='addevent'),
    path('event', viewevent.as_view(), name='event'),       
    path('homepage',viewhomepage.as_view(),name='homepage'),
    path('deletebooking/<int:id>',deletebooking.as_view(),name='deletebooking'),
    path('deleteevent/<int:id>',deleteevent.as_view(),name='deleteevent'),


]
