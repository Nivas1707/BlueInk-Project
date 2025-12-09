# Blue Ink House Platform - Technical Documentation

## Architecture Overview

The Blue Ink House platform follows Django's MVT (Model-View-Template) architecture with a modular app-based structure.

### Directory Structure

\`\`\`
blueinkhouse-author-book-platform/
├── blueinkhouse/                    # Project root configuration
│   ├── __init__.py
│   ├── settings.py                  # Project settings
│   ├── urls.py                      # Main URL router
│   └── wsgi.py                      # WSGI application
│
├── authors/                         # Authors app
│   ├── migrations/                  # Database migrations
│   ├── __init__.py
│   ├── admin.py                     # Django admin configuration
│   ├── apps.py                      # App configuration
│   ├── models.py                    # Author model
│   ├── forms.py                     # Author forms
│   ├── views.py                     # Author views
│   └── urls.py                      # Authors URL routing
│
├── books/                           # Books app
│   ├── migrations/                  # Database migrations
│   ├── __init__.py
│   ├── admin.py                     # Django admin configuration
│   ├── apps.py                      # App configuration
│   ├── models.py                    # Book model
│   ├── forms.py                     # Book forms
│   ├── views.py                     # Book views
│   └── urls.py                      # Books URL routing
│
├── templates/                       # HTML templates
│   ├── base.html                    # Base template
│   ├── authors/
│   │   ├── add.html                 # Create author form
│   │   ├── list.html                # Authors list
│   │   └── approve.html             # Approve author page
│   └── books/
│       ├── add.html                 # Create book form
│       └── list.html                # Books list
│
├── media/                           # User uploaded files
│   ├── authors/                     # Author profile images
│   └── books/                       # Book cover images
│
├── manage.py                        # Django management script
├── requirements.txt                 # Python dependencies
├── tests.py                         # Test suite
├── README.md                        # Project README
└── DOCS.md                          # This documentation
\`\`\`

## Data Models

### Author Model

The Author model represents a content creator on the platform.

\`\`\`python
class Author(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='authors/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
\`\`\`

**Key Characteristics:**
- Email must be unique across the platform
- Status defaults to 'pending' upon creation
- Supports profile image upload
- Automatically tracks creation timestamp
- Provides `number_of_books` property for counting related books

### Book Model

The Book model represents a published work by an author.

\`\`\`python
class Book(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    cover_image = models.ImageField(upload_to='books/', blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)
\`\`\`

**Key Characteristics:**
- Foreign key relationship with Author
- Supports cover image upload
- Genre field for categorization
- Automatically tracks creation timestamp
- Cascade delete with author

## Views & URL Routing

### Authors App

#### `create_author` View

**URL:** `/authors/add/`

**Purpose:** Create a new author

**Logic:**
1. Renders form on GET request
2. Validates and saves author on POST
3. Author status automatically set to 'pending'
4. Redirects to author list on success

#### `list_authors` View

**URL:** `/authors/list/`

**Features:**
- Display all authors
- Filter by status (pending/approved)
- Search by name or email
- Show book count for each author

**Query Parameters:**
- `status`: Filter by status (pending/approved)
- `q`: Search query

#### `approve_author` View

**URL:** `/authors/<author_id>/approve/`

**Logic:**
1. Display author details for confirmation
2. Update author status to 'approved' on POST
3. Add success message
4. Redirect to author list

### Books App

#### `create_book` View

**URL:** `/books/add/`

**Features:**
- Form displays only approved authors
- Validates book data
- Supports cover image upload
- Shows warning if no approved authors exist

#### `list_books` View

**URL:** `/books/list/`

**Features:**
- Display all books with author info
- Search functionality across:
  - Book title
  - Genre
  - Author name
- Query parameter: `q` for search

## Forms

### AuthorForm

**Fields:**
- name: CharField with placeholder
- email: EmailField
- bio: Textarea
- profile_image: FileInput (image only)

**Validation:**
- Email uniqueness enforced by model
- All fields have appropriate widgets

### BookForm

**Fields:**
- title: CharField
- description: Textarea
- genre: CharField
- cover_image: FileInput
- author: ModelChoiceField

**Custom Logic:**
- Author queryset filtered to approved authors only in `__init__`
- Prevents book creation for unapproved authors

## Authentication & Authorization

Currently, the platform does not implement authentication. All views are publicly accessible.

**Future Enhancement:** Implement user authentication to restrict:
- Author creation to registered users
- Author approval to admin users
- Book creation to respective author users

## Business Logic

### Author Status Workflow

\`\`\`
Created (pending) → Approval Action → Approved
                                   └─→ Can Add Books
\`\`\`

### Book Creation Constraints

- Books can ONLY be created for approved authors
- Form automatically filters to approved authors
- Model validation prevents book creation for pending authors

## File Upload Handling

### Configuration

\`\`\`python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
\`\`\`

### Upload Destinations

- Author profile images: `media/authors/`
- Book cover images: `media/books/`

### Production Deployment

For production, configure AWS S3 or similar cloud storage:

\`\`\`python
# Use django-storages for S3
DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
\`\`\`

## Testing Strategy

### Test Coverage

1. **Model Tests**
   - Author creation with pending status
   - Email uniqueness validation
   - Author approval workflow
   - Book creation for approved authors

2. **View Tests**
   - Form rendering and validation
   - Author listing and filtering
   - Search functionality
   - Status-based operations

3. **Integration Tests**
   - End-to-end workflows
   - Database integrity

### Running Tests

\`\`\`bash
# Run all tests
python manage.py test

# Run specific test class
python manage.py test tests.AuthorModelTests

# Run with verbose output
python manage.py test --verbosity=2
\`\`\`

## Frontend Design

### Color Scheme

- Primary: #2c3e50 (Dark Blue-Gray)
- Accent: #3498db (Bright Blue)
- Success: #27ae60 (Green)
- Danger: #e74c3c (Red)
- Light: #ecf0f1 (Off-White)
- Dark: #34495e (Dark)

### Components

- **Navigation**: Fixed top navbar with links to main features
- **Cards**: Used for author and book display with hover effects
- **Forms**: Bootstrap-styled forms with validation feedback
- **Badges**: Status indicators and counts

### Responsive Design

- Mobile-first approach
- Bootstrap grid system for layouts
- Responsive navigation with toggle
- Optimized images

## Security Considerations

### Current Implementation

- CSRF protection enabled
- SQL injection prevention through ORM
- XSS protection via template escaping

### Recommendations for Production

- Set `DEBUG = False`
- Use strong `SECRET_KEY`
- Enable HTTPS
- Implement authentication
- Add rate limiting
- Use environment variables for sensitive data
- Implement request logging
- Add input sanitization for user-generated content

## Performance Optimization

### Database Queries

- Use `select_related()` for foreign key relationships
- Implement pagination for large datasets
- Add database indexes on frequently queried fields

### Caching

- Consider caching author/book lists
- Cache image files
- Implement page caching for read-heavy operations

### Code Examples

\`\`\`python
# Optimized query with select_related
books = Book.objects.select_related('author').all()

# Index on frequently searched fields
class Book(models.Model):
    title = models.CharField(max_length=255, db_index=True)
    genre = models.CharField(max_length=100, db_index=True)
\`\`\`

## Deployment Guide

### Requirements

- Python 3.10+
- PostgreSQL (recommended for production)
- Nginx or Apache
- Gunicorn or uWSGI

### Steps

1. Clone repository
2. Create virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Configure settings for production
5. Run migrations: `python manage.py migrate`
6. Collect static files: `python manage.py collectstatic`
7. Run application with Gunicorn
8. Configure reverse proxy (Nginx)

### Environment Variables

\`\`\`
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DATABASE_URL=postgresql://user:password@host/dbname
\`\`\`

## Troubleshooting

### Common Issues

1. **ImageField not saving**
   - Ensure Pillow is installed: `pip install Pillow`
   - Check MEDIA_ROOT and MEDIA_URL configuration

2. **Static files not loading**
   - Run: `python manage.py collectstatic`
   - Check STATIC_ROOT and STATIC_URL

3. **Database errors**
   - Run migrations: `python manage.py migrate`
   - Check database configuration

4. **Form validation errors**
   - Check form.errors in template
   - Review model validation methods

## Development Workflow

### Making Changes

1. Update model if needed
2. Create migration: `python manage.py makemigrations`
3. Apply migration: `python manage.py migrate`
4. Update views and templates
5. Write tests
6. Test locally: `python manage.py runserver`

### Adding New Features

1. Create new app: `python manage.py startapp feature_name`
2. Define models in `models.py`
3. Create forms in `forms.py`
4. Create views in `views.py`
5. Configure URLs in `urls.py`
6. Create templates
7. Add to INSTALLED_APPS in settings.py

## Future Enhancements

1. **REST API**
   - Implement Django REST Framework
   - JSON endpoints for mobile clients
   - API authentication with JWT

2. **Advanced Features**
   - Reviews and ratings
   - Wishlist functionality
   - Recommendations engine
   - Social sharing

3. **Admin Interface**
   - Custom admin dashboard
   - Bulk operations
   - Export functionality

4. **DevOps**
   - Docker containerization
   - CI/CD pipeline
   - Automated testing
   - Cloud deployment

## References

- Django Documentation: https://docs.djangoproject.com/
- Django Best Practices: https://docs.djangoproject.com/en/stable/topics/
- Bootstrap Documentation: https://getbootstrap.com/docs/
