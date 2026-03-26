from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('secure/', views.secure),
]
# http://127.0.0.1:8000/secure/
# <script>alert("Hacked")</script>