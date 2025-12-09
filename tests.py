"""Tests for the Blue Ink House platform."""
from django.test import TestCase, Client
from django.urls import reverse
from authors.models import Author
from books.models import Book

class AuthorModelTests(TestCase):
    """Test cases for Author model."""
    
    def test_create_author_with_pending_status(self):
        """Test creating an author with default pending status."""
        author = Author.objects.create(
            name="Jane Austen",
            email="jane@example.com",
            bio="British novelist"
        )
        self.assertEqual(author.status, 'pending')
        self.assertEqual(author.name, "Jane Austen")
        self.assertEqual(author.number_of_books, 0)
    
    def test_author_email_unique(self):
        """Test that author email must be unique."""
        Author.objects.create(name="Author One", email="test@example.com")
        with self.assertRaises(Exception):
            Author.objects.create(name="Author Two", email="test@example.com")
    
    def test_approve_author(self):
        """Test approving an author."""
        author = Author.objects.create(
            name="Test Author",
            email="test@example.com",
            status='pending'
        )
        author.status = 'approved'
        author.save()
        self.assertEqual(author.status, 'approved')

class BookModelTests(TestCase):
    """Test cases for Book model."""
    
    def setUp(self):
        """Create test author."""
        self.author = Author.objects.create(
            name="Test Author",
            email="author@example.com",
            status='approved'
        )
    
    def test_create_book_for_approved_author(self):
        """Test creating a book for an approved author."""
        book = Book.objects.create(
            title="Test Book",
            description="Test Description",
            genre="Fiction",
            author=self.author
        )
        self.assertEqual(book.title, "Test Book")
        self.assertEqual(book.author, self.author)
        self.assertEqual(self.author.number_of_books, 1)

class AuthorViewTests(TestCase):
    """Test cases for Author views."""
    
    def setUp(self):
        self.client = Client()
    
    def test_create_author_page(self):
        """Test accessing the create author page."""
        response = self.client.get(reverse('create_author'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'authors/add.html')
    
    def test_author_list_page(self):
        """Test accessing the author list page."""
        response = self.client.get(reverse('author_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'authors/list.html')
    
    def test_list_authors(self):
        """Test listing authors."""
        Author.objects.create(name="Author 1", email="author1@example.com")
        Author.objects.create(name="Author 2", email="author2@example.com")
        
        response = self.client.get(reverse('author_list'))
        self.assertEqual(len(response.context['authors']), 2)
    
    def test_search_authors(self):
        """Test searching authors."""
        Author.objects.create(name="John Doe", email="john@example.com")
        Author.objects.create(name="Jane Smith", email="jane@example.com")
        
        response = self.client.get(reverse('author_list'), {'q': 'John'})
        self.assertEqual(len(response.context['authors']), 1)

class BookViewTests(TestCase):
    """Test cases for Book views."""
    
    def setUp(self):
        self.client = Client()
        self.author = Author.objects.create(
            name="Test Author",
            email="author@example.com",
            status='approved'
        )
    
    def test_book_list_page(self):
        """Test accessing the book list page."""
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'books/list.html')
    
    def test_list_books(self):
        """Test listing books."""
        Book.objects.create(
            title="Book 1",
            description="Desc 1",
            genre="Fiction",
            author=self.author
        )
        Book.objects.create(
            title="Book 2",
            description="Desc 2",
            genre="Mystery",
            author=self.author
        )
        
        response = self.client.get(reverse('book_list'))
        self.assertEqual(len(response.context['books']), 2)
    
    def test_search_books_by_title(self):
        """Test searching books by title."""
        Book.objects.create(
            title="The Great Adventure",
            description="Desc",
            genre="Fiction",
            author=self.author
        )
        
        response = self.client.get(reverse('book_list'), {'q': 'Adventure'})
        self.assertEqual(len(response.context['books']), 1)
    
    def test_search_books_by_genre(self):
        """Test searching books by genre."""
        Book.objects.create(
            title="Mystery Book",
            description="Desc",
            genre="Mystery",
            author=self.author
        )
        
        response = self.client.get(reverse('book_list'), {'q': 'Mystery'})
        self.assertEqual(len(response.context['books']), 1)
    
    def test_search_books_by_author(self):
        """Test searching books by author name."""
        Book.objects.create(
            title="Book Title",
            description="Desc",
            genre="Fiction",
            author=self.author
        )
        
        response = self.client.get(reverse('book_list'), {'q': 'Test Author'})
        self.assertEqual(len(response.context['books']), 1)
