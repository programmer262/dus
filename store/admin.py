from django.contrib import admin
from store.models import *
import csv
from django_summernote.admin import SummernoteModelAdmin
import datetime
from django.http import HttpResponse
def customer (request,*args,**kwargs):
        name =  "hold on 5sec or less ....."
        return print(name)

def export_to_csv(modeladmin, request, queryset):
        opts = modeladmin.model._meta
        content_disposition = 'attachment; filename=\{{opts.verbose_name}}\.csv'
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = content_disposition
        writer = csv.writer(response)
        fields = [field for field in opts.get_fields() if not \
                field.many_to_many and not field.one_to_many]
# Write a first row with header information
        writer.writerow([field.verbose_name for field in fields])
# Write data rows
        for obj in queryset:
                data_row = []
                for field in fields:
                        value = getattr(obj, field.name)
                        if isinstance(value, datetime.datetime):
                                value = value.strftime('%d/%m/%Y')
                        data_row.append(value)
                writer.writerow(data_row)
        return response
export_to_csv.short_description = 'Export to CSV'
admin.site.site_header = "Programmer262 Demo"

admin.site.register(Customer)
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
        list_display = ['customer']
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
        list_display = ('product','order','quantity')
        list_filter = ['quantity']
admin.site.register(Information)
admin.site.register(Category)
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
        list_display = ('Your_Name', 'Your_Email', 'product', 'created', 'active')
        list_filter = ('active', 'created', 'updated')
        search_fields = ('Your_Name', 'Your_Email', 'Your_Comment')
        actions = [export_to_csv]
@admin.register(Product)
class ProductAdmin(SummernoteModelAdmin,admin.ModelAdmin):
        list_display = ('name','digital','price','categorie')
        actions = [export_to_csv]
        sortable_by=["price"] 
        list_filter = ["categorie","price","digital"]
@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):
        list_display = ('customer','order','address','city','state','zipcode','country','phone','livraison','date_added',)
        actions = [export_to_csv,customer]

admin.site.register(home_sliders)
