"""Book model for the Blue Ink House platform."""
from django.db import models
from authors.models import Author

class Book(models.Model):
    """Book model linked to approved authors."""
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    cover_image = models.ImageField(upload_to='books/', blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} by {self.author.name}"
    
    def clean(self):
        """Ensure author is approved before book creation."""
        if self.author.status != 'approved':
            raise ValueError(f"Cannot add books for unapproved author: {self.author.name}")
