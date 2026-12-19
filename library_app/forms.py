from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'date_published', 'is_read']
        widgets = {
            'date_published': forms.DateInput(attrs={'type': 'date'}),
        }