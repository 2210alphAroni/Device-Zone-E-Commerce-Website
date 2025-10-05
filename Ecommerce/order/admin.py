from django.contrib import admin
from django.contrib.admin.sites import site
from order.models import Order

# Register your models here.

class OrderAdmin(admin.ModelAdmin):
    list_display=('name','phone','address','cart_data','total_amount','created_at')
admin.site.register(Order,OrderAdmin)