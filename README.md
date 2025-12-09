# Blue Ink House - Author & Book Management Platform

A Django-based web application for managing authors and books. Authors are created with a pending status and must be approved before they can add books to the platform.

## Features

- **Author Management**: Create authors with profile images and biographical information
- **Author Approval Workflow**: Approve pending authors to enable book creation
- **Book Management**: Add books only for approved authors
- **Search Functionality**: Search books by title, genre, or author name
- **Responsive UI**: Clean Bootstrap-based interface
- **Image Uploads**: Support for author profile images and book cover images

## Tech Stack

- **Framework**: Django 5.x
- **Database**: SQLite 3
- **Frontend**: Django Template Engine + Bootstrap 5
- **Language**: Python 3.10+

## Project Structure

\`\`\`
blueinkhouse/
├── blueinkhouse/          # Project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── authors/               # Author app
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── books/                 # Book app
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── templates/             # HTML templates
│   ├── base.html
│   ├── authors/
│   └── books/
├── media/                 # Uploaded files
├── manage.py
└── requirements.txt
\`\`\`

## Installation

### Prerequisites

- Python 3.10+
- pip

### Setup Instructions

#### Windows

\`\`\`bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
\`\`\`

#### macOS / Linux

\`\`\`bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
\`\`\`

## Usage

### Access the Application

Open your browser and navigate to:
- **Home Page**: http://localhost:8000/
- **Add Author**: http://localhost:8000/authors/add/
- **Authors List**: http://localhost:8000/authors/list/
- **Add Book**: http://localhost:8000/books/add/
- **Books List**: http://localhost:8000/books/list/
- **Admin Panel**: http://localhost:8000/admin/

### Creating an Author

1. Navigate to "Add Author"
2. Fill in the author details (name, email, bio, profile image)
3. Submit the form
4. Author is created with "Pending" status

### Approving an Author

1. Go to "Authors" list
2. Find the pending author
3. Click "Approve" button
4. Confirm the approval

### Adding a Book

1. Navigate to "Add Book"
2. Select an approved author from the dropdown
3. Enter book details (title, genre, description, cover image)
4. Submit the form

### Searching Books

1. Go to "Books" list
2. Use the search box to search by:
   - Book title
   - Genre
   - Author name

## Testing

Run all tests:

\`\`\`bash
python manage.py test
\`\`\`

Run specific test class:

\`\`\`bash
python manage.py test tests.AuthorModelTests
\`\`\`

Run specific test:

\`\`\`bash
python manage.py test tests.AuthorModelTests.test_create_author_with_pending_status
\`\`\`

## Database Models

### Author Model

| Field | Type | Description |
|-------|------|-------------|
| id | AutoField | Primary Key |
| name | CharField(255) | Author name |
| email | EmailField | Unique email address |
| bio | TextField | Author biography |
| profile_image | ImageField | Profile photo |
| status | CharField | pending/approved (default: pending) |
| created_at | DateTimeField | Auto timestamp |

### Book Model

| Field | Type | Description |
|-------|------|-------------|
| id | AutoField | Primary Key |
| title | CharField(255) | Book title |
| description | TextField | Book description |
| genre | CharField(100) | Genre/category |
| cover_image | ImageField | Cover image |
| author | ForeignKey | Reference to Author |
| created_at | DateTimeField | Auto timestamp |

## Business Rules

- Authors are created with status = "pending" by default
- Books can only be added for authors with status = "approved"
- Author email addresses must be unique
- Only approved authors appear in the book creation form

## API Endpoints (Template-based)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /authors/add/ | Create author form |
| GET | /authors/list/ | List all authors |
| GET | /authors/<id>/approve/ | Approve author form |
| GET | /books/add/ | Create book form |
| GET | /books/list/ | List all books |
| GET | /books/list/?q=<query> | Search books |

## Future Enhancements

- REST API with Django REST Framework
- User authentication and permissions
- Pagination for large datasets
- Book editing and deletion
- Author profile pages
- Admin dashboard
- Docker containerization
- Deployment to cloud platforms (Render, Railway, AWS)

## License

Confidential - Created for Blue Ink House SDE Intern Assignment
