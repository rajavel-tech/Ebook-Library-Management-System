from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    published_year = models.IntegerField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    # File uploads (stored in media/)
    pdf = models.FileField(upload_to='books/pdfs/', null=True, blank=True)
    cover = models.ImageField(upload_to='books/covers/', null=True, blank=True)

    genre = models.CharField(max_length=50, blank=True, null=True)
    language = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.title