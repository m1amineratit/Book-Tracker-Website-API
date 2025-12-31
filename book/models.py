from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Book(models.Model):
    title = models.CharField(max_length=250)
    author = models.CharField(max_length=100)
    description = models.TextField()
    cover_image = models.ImageField(upload_to='images/')
    genre = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class UserBook(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    rating = models.CharField(max_length=5)
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Status(models.TextChoices):
        READING = "READING", "Reading"
        COMPLETED = "COMPLETED", "Completed"
        WANT_TO_READ = "WANT_TO_READ", "Want to Read"

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.WANT_TO_READ,
    )