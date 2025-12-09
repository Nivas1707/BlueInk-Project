"""Forms for author creation and management."""
from django import forms
from .models import Author

class AuthorForm(forms.ModelForm):
    """Form for creating and editing authors."""
    
    class Meta:
        model = Author
        fields = ['name', 'email', 'bio', 'profile_image']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter unique email address',
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter author biography',
            }),
            'profile_image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
            }),
        }
