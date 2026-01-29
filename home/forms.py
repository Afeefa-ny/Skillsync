from django import forms
from .models import Contact,Profile
from django.contrib.auth.forms import AuthenticationForm

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = "__all__"



class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'email', 'phone', 'skill', 'course', 'profile_pic']

