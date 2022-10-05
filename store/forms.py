from django.forms import ModelForm
from django import forms
from .models import *
from django.contrib.auth.models import User as us
class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ('Your_Name', 'Your_Email', 'Your_Comment')
        widgets = {
            'Your_Name': forms.TextInput(attrs={'placeholder': 'Enter Your Name','class':'form-control'}),
            'Your_Email':forms.EmailInput(attrs={'placeholder':'Enter your email adress please','class':'form-control'}),
            'Your_Comment': forms.Textarea(
                attrs={'placeholder': 'Enter Your comments here','class':'form-control'}),
        }
class ContactForm(ModelForm):
    class Meta:
        model = Contact
        fields = ('name','email','message')
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter Your Name','class':'form-control'}),
            'email':forms.EmailInput(attrs={'placeholder':'Enter your email adress please','class':'form-control'}),
            'message': forms.Textarea(
                attrs={'placeholder': 'Enter Your comments here','class':'form-control'}),
        }
