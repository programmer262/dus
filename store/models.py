from cgitb import text
from collections import UserString
from distutils.command.upload import upload
from django.forms import ChoiceField
from pydoc import describe
from django.db import models
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.http import JsonResponse
import json
import datetime
from django.urls import reverse
from django.conf import settings
from accounts.models import *
# Create your models here.
#this is the profile model for sellers

    

#Profile for the Customer
class Customer(models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=200, null=True)
    email = models.CharField(max_length=200)

    def __str__(self):
        return self.name


#Categories Model
class Category(models.Model):
    nom = models.CharField(max_length=100)
    class Meta:
        ordering = ('nom',)
        verbose_name =  'Category'
        verbose_name_plural = 'Categories'
    def __str__(self):
        return self.nom
# Product model
class Product(models.Model):
    profile = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True)
    categorie = models.ForeignKey(Category, on_delete=models.SET_NULL,null=True,blank=True,db_index=True)
    name = models.CharField(max_length=200)
    price = models.FloatField()
    digital = models.BooleanField(default=False,null=True, blank=True)
    image = models.ImageField(upload_to="main_images/")
    image1 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image2 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image3 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image4 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image5 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image6 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image7 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image8 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    image9 = models.ImageField(null=True, blank=True,upload_to="images_secondary")
    Description = models.TextField()
    class Meta:
        ordering = ('-price',)
        verbose_name =  'Product'
        verbose_name_plural = 'Products'
    def __str__(self):
        return self.name
    def get_absolute_url(self):
        return reverse('store:view',args=[self.id])
    @property
    def imageURL(self):
        try:
            url = self.image.url
        except:
            url = ''
        return url
#Order model
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    date_ordered = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    transaction_id = models.CharField(max_length=100, null=True)
    def __str__(self):
        return str(self.id)
    class Meta:
        verbose_name =  'Order'
        verbose_name_plural = 'Orders'

    @property
    def shipping(self):
        shipping = False
        orderitems = self.orderitem_set.all()
        for i in orderitems:
            if i.product.digital == False:
                shipping = True
        return shipping

    @property
    def get_cart_total(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.get_total for item in orderitems])
        return total 

    @property
    def get_cart_items(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.quantity for item in orderitems])
        return total 
#Order tha has the relation witb product and order
class OrderItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=0, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name =  'OrderItem'
        verbose_name_plural = 'OrderItems'
    @property
    def get_total(self):
        total = self.product.price * self.quantity
        return total
    
#shipping Adress
class ShippingAddress(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    address = models.CharField(max_length=200, null=False)
    city = models.CharField(max_length=200, null=False)
    state = models.CharField(max_length=200, null=False)
    zipcode = models.CharField(max_length=200, null=False)
    country = models.CharField(max_length=200, null=False)
    phone = models.CharField(max_length=200, null=True)
    livraison = models.CharField(max_length=50, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name =  'Shipping Adress'
        verbose_name_plural = 'Shippping Adresses'
    def __str__(self):
        return self.livraison
# Information models 
class Information(models.Model):  
    quantity = models.IntegerField(default=0, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    address = models.CharField(max_length=200, null=False)
    city = models.CharField(max_length=200, null=False)
    state = models.CharField(max_length=200, null=False)
    zipcode = models.CharField(max_length=200, null=False)
    country = models.CharField(max_length=200, null=False)
    phone = models.CharField(max_length=200, null=True)
    livraison = models.CharField(max_length=50, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return str(self.id)
        
    @property
    def shipping(self):
        shipping = False
        orderitems = self.orderitem_set.all()
        for i in orderitems:
            if i.product.digital == False:
                shipping = True
        return shipping

    @property
    def get_cart_total(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.get_total for item in orderitems])
        return total 

    @property
    def get_cart_items(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.quantity for item in orderitems])
        return total 
        
    @property
    def get_total(self):
        total = self.product.price * self.quantity
        return total
class Comment(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='comments')
    Your_Name = models.CharField(max_length=80,)
    Your_Email = models.EmailField()
    Your_Comment = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=True)
    class Meta:
        ordering = ('created',)
    def __str__(self):
        return f'Comment by {self.Your_Name} on {self.product}'
class home_sliders(models.Model):
    label = models.CharField(max_length=300)
    Image = models.ImageField(upload_to="Home_slider/")
    text = models.TextField(null=True,blank=True)
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=200)
    message= models.TextField()