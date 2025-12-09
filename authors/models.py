"""Author model for the Blue Ink House platform."""
from django.db import models
from django.core.exceptions import ValidationError

class Author(models.Model):
    """Author model with profile image and approval workflow."""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
    ]
    
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='authors/', blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.status})"
    
    @property
    def number_of_books(self):
        """Return the count of books for this author."""
        return self.books.count()
    
    def clean(self):
        """Validate author data."""
        if not self.name or not self.name.strip():
            raise ValidationError("Author name cannot be empty.")
