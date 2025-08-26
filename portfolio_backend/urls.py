from django.urls import path, include
from .views import allowedusersView


urlpatterns = [
    path('allowed-users/', allowedusersView.as_view()),
]