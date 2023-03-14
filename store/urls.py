from django.urls import path
from store import views
app_name = 'store'

urlpatterns = [
    path('store/',views.store,name='products'),
    path('',views.home,name='home'),
    path('chekout/',views.chekout,name='chekout'),
    path('cart/',views.cart,name='cart'),
    path('view/<str:pk>',views.view,name='view'),
    path('map/',views.map,name='map'),
    path('update_item/', views.updateItem, name="update_item"),
	path('process_order/', views.processOrder, name="process_order"),
    path('contact/', views.contact, name='contact'),
    path('<str:post_id>/share/',views.post_share, name='post_share'),
]


	
