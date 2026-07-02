from django.urls import path
from .views import MeAPIView, ChangePasswordAPIView

urlpatterns = [
    path('me/', MeAPIView, name='me'),
    path('change-password/', ChangePasswordAPIView, name='change-password'),
]
