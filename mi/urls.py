from django.urls import path
from mi.views import *
app_name = 'other than that'

urlpatterns = [
    path('captain/',captain,name='captain'),
    path('viceCaptain/',viceCaptain,name='viceCaptain')
]
