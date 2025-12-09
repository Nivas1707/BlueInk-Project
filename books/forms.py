"""Forms for book creation and management."""
from django import forms
from .models import Book
from authors.models import Author

class BookForm(forms.ModelForm):
    """Form for creating and editing books."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show approved authors in the dropdown
        self.fields['author'].queryset = Author.objects.filter(status='approved')
    
    class Meta:
        model = Book
        fields = ['title', 'description', 'genre', 'cover_image', 'author']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book title',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter book description',
            }),
            'genre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Fiction, Mystery, Science Fiction',
            }),
            'cover_image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
            }),
            'author': forms.Select(attrs={
                'class': 'form-control',
            }),
        }
