from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .forms import BookForm
from .models import Book

# Create your views here.
@never_cache
def bookshelf(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('bookshelf')
    else:
        form = BookForm()

    query = request.GET.get("q", "").strip()
    books = Book.objects.order_by("-id")
    if query:
        books = books.filter(
            Q(title__icontains=query)
            | Q(author__icontains=query)
            | Q(genre__icontains=query)
        )

    return render(request, "bookshelf.html", {"form": form, "books": books, "query": query})

@never_cache
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("bookshelf")
    else:
        form = BookForm(instance=book)

    return render(request, "edit_book.html", {"form": form, "book": book})

@require_POST
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    return redirect("bookshelf")