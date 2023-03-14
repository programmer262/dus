from django.forms import ModelForm
from django import forms
from .models import *
from django.contrib.auth.models import User as us
from store.models import Product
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
class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields='__all__'
        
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

class EmailPostForm(forms.Form):
    name = forms.CharField(max_length=25,required=False,widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(required=False,widget=forms.TextInput(attrs={'class':'form-control'}))
    to = forms.EmailField(required=False,widget=forms.TextInput(attrs={'class':'form-control'}))
    comments = forms.CharField(required=False,widget=forms.Textarea(attrs={'class':'form-control'}))
<<<<<<< HEAD
class Product(forms.Form):
    class Meta:
        fields = "__all__"
=======
>>>>>>> 2b19d062671882532e1e1ddbab0cf9dc094af088
