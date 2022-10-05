from django.shortcuts import redirect, render
from django.http import JsonResponse
import json
import datetime
from .models import * 
from .utils import cookieCart, cartData, guestOrder
from django.contrib.auth import authenticate, login, logout
from .forms import *
from django.contrib.auth.models import User 


def home(request):
    data = cartData(request)

    cartItems = data['cartItems']
    order = data['order']
    items = data['items']
    products =  Product.objects.all().order_by('?')
    sliders = home_sliders.objects.all()
    context = {'products':products, 'cartItems':cartItems,'sliders':sliders}
    return render(request,'home.html',context)

def store(request):
    data = cartData(request)

    cartItems = data['cartItems']
    order = data['order']
    items = data['items']
    categorie = request.GET.get('categorie')
    if categorie == None:
        products = Product.objects.all()
    else:
        products = Product.objects.filter(categorie__nom=categorie)
    categories = Category.objects.all()
    context = {'products':products, 'cartItems':cartItems,'categories':categories}
    return render(request, 'store.html', context)
    
def cart(request):
    data = cartData(request)

    cartItems = data['cartItems']
    order = data['order']
    items = data['items']

    context = {'items':items, 'order':order, 'cartItems':cartItems}
    return render(request, 'cart.html', context)

def chekout(request):
    data = cartData(request)
    
    cartItems = data['cartItems']
    order = data['order']
    items = data['items']

    context = {'items':items, 'order':order, 'cartItems':cartItems}
    return render(request, 'chekout.html', context)

def updateItem(request):
    data = json.loads(request.body)
    productId = data['productId']
    action = data['action']
    print('Action:', action)
    print('Product:', productId)

    customer = request.user.customer
    product = Product.objects.get(id=productId)
    order, created = Order.objects.get_or_create(customer=customer, complete=False)

    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

    if action == 'add':
        orderItem.quantity = (orderItem.quantity + 1)
    elif action == 'remove':
        orderItem.quantity = (orderItem.quantity - 1)

    orderItem.save()

    if orderItem.quantity <= 0:
        orderItem.delete()

    return JsonResponse('Item was added', safe=False)

def processOrder(request):
    transaction_id = datetime.datetime.now().timestamp()
    data = json.loads(request.body)

    if request.user.is_authenticated:
        customer = request.user.customer
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
    else:
        customer, order = guestOrder(request, data)

    total = float(data['form']['total'])
    order.transaction_id = transaction_id

    if total == order.get_cart_total:
        order.complete = True
    order.save()

    if order.shipping == True:
        ShippingAddress.objects.create(
        customer=customer,
        order=order,
        address=data['shipping']['address'],
        city=data['shipping']['city'],
        state=data['shipping']['state'],
        zipcode=data['shipping']['zipcode'],
        country=data['shipping']['country'],
        phone=data['shipping']['phone'],
        livraison=data['shipping']['livraison'],
        )

    return JsonResponse('Payment submitted..', safe=False)

def view(request,pk):
    data = cartData(request)
    product = Product.objects.get(id=pk)
    cartItems = data['cartItems']
    order = data['order']
    items = data['items']
    comments = product.comments.filter(active=True)
    new_comment = None
    if request.method == 'POST':
# A comment was posted
        form = CommentForm(data=request.POST)
        if form.is_valid():
# Create Comment object but don't save to database yet
            new_comment = form.save(commit=False)
# Assign the current post to the comment
            new_comment.product = product
# Save the comment to the database
            new_comment.save()
            return redirect('store')
    else:
        form = CommentForm()

    context = {'product':product, 'cartItems':cartItems,'comments': comments,'new_comment': new_comment,'form': form}
    return render(request, 'view.html', context)
from django.contrib.auth.decorators import login_required
@login_required
def map(request):
    data = cartData(request)

    cartItems = data['cartItems']
    order = data['order']
    items = data['items']

    products = Product.objects.all()
    orders = OrderItem.objects.all()
    
    context = {'products':products, 'cartItems':cartItems,'orders':orders}
    return render(request, 'map.html', context)
def contact(request):
    data = cartData(request)
    cartItems = data['cartItems']
    contact = ContactForm()
    if request.method == 'POST':
        contact = ContactForm(request.POST)
        if contact.is_valid():
            contact.save()
            return redirect('home')
    context ={'contact':contact,'cartItems':cartItems}
    return render(request,'contact.html',context)