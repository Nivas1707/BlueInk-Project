"""Views for author management."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Author
from .forms import AuthorForm

def create_author(request):
    """Create a new author with pending status."""
    if request.method == 'POST':
        form = AuthorForm(request.POST, request.FILES)
        if form.is_valid():
            author = form.save()
            messages.success(request, f'Author "{author.name}" created successfully with pending status.')
            return redirect('author_list')
    else:
        form = AuthorForm()
    
    return render(request, 'authors/add.html', {'form': form})

def list_authors(request):
    """List all authors with filtering by status."""
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('q', '')
    
    authors = Author.objects.all()
    
    if status_filter in ['pending', 'approved']:
        authors = authors.filter(status=status_filter)
    
    if search_query:
        authors = authors.filter(
            Q(name__icontains=search_query) | 
            Q(email__icontains=search_query)
        )
    
    context = {
        'authors': authors,
        'status_filter': status_filter,
        'search_query': search_query,
    }
    
    return render(request, 'authors/list.html', context)

def approve_author(request, author_id):
    """Approve a pending author."""
    author = get_object_or_404(Author, id=author_id)
    
    if request.method == 'POST':
        if author.status == 'pending':
            author.status = 'approved'
            author.save()
            messages.success(request, f'Author "{author.name}" has been approved.')
            return redirect('author_list')
        else:
            messages.warning(request, f'Author "{author.name}" is already approved.')
            return redirect('author_list')
    
    return render(request, 'authors/approve.html', {'author': author})
