from django import forms
from .models import comment
class CommentForm(forms.ModelForm):
    class Meta:
        model = comment
        fields = ['name', 'email', 'body']

        widgets={
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'John Doe',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'john@example.com',
              
            }),
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Your comment here...',
                'rows': 5
            })
        }