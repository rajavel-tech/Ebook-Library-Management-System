from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Book

@login_required
def library_home(request):
    books = Book.objects.all()
    return render(request, "home.html", {"books": books})
