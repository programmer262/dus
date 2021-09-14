from django.urls import path
from . import views

urlpatterns = [
    path('',views.store,name='store'),
    path('chekout/',views.chekout,name='chekout'),
    path('cart/',views.cart,name='cart'),
    path('view/',views.view,name='view'),
    path('map/',views.map,name='map'),
    path('update_item/', views.updateItem, name="update_item"),
	path('process_order/', views.processOrder, name="process_order"),

]


	
