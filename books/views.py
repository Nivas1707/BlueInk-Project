"""Views for book management."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Book
from .forms import BookForm
from authors.models import Author

def create_book(request):
    """Create a new book for an approved author."""
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                book = form.save()
                messages.success(request, f'Book "{book.title}" created successfully.')
                return redirect('book_list')
            except ValueError as e:
                messages.error(request, str(e))
    else:
        form = BookForm()
    
    # Check if there are any approved authors
    approved_authors = Author.objects.filter(status='approved').exists()
    context = {
        'form': form,
        'approved_authors': approved_authors,
    }
    
    return render(request, 'books/add.html', context)

def list_books(request):
    """List all books with search functionality."""
    search_query = request.GET.get('q', '')
    books = Book.objects.select_related('author')
    
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(genre__icontains=search_query) |
            Q(author__name__icontains=search_query)
        )
    
    context = {
        'books': books,
        'search_query': search_query,
    }
    
    return render(request, 'books/list.html', context)
