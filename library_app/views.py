from django.shortcuts import redirect, render
from .forms import BookForm
from .models import Book

# Create your views here.
def bookshelf(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('bookshelf')
    else:
        form = BookForm()

    books = Book.objects.all()
    return render(request, 'bookshelf.html', {'form': form, 'books': books})