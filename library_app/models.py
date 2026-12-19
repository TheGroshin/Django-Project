from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField()
    author = models.CharField()
    genre = models.CharField()
    date_published = models.DateField(blank=True)
    is_read = models.BooleanField(default=False)