from django.contrib import admin
from .models import *
admin.site.site_header = "ZEUS"
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(Product)
admin.site.register(OrderItem)
admin.site.register(ShippingAddress)
admin.site.register(Information)
