from django.urls import path
from . import views

app_name = "books"   # ✅ add this line

urlpatterns = [
    path("", views.library_home, name="library_home"),
]
