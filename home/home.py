from django import forms
from .models import JobApplication

class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['name', 'course', 'skills', 'resume']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'course': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your course'}),
            'skills': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your skills (comma separated)'}),
            'resume': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
