from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField()
    author = models.CharField(db_column="author_name")
    genre = models.CharField()
    date_published = models.DateField(blank=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        db_table = "library_app_bookshelf"

    def __str__(self):
        return f"{self.title} by {self.author_name}"