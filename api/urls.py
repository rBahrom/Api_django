from django.urls import path
from api.views import *
urlpatterns = [
    path('', api_view, name='api_view'),
]