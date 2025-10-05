from django.contrib import admin
from django.contrib.admin.sites import site
from accessories.models import Accessoriesinfo

# Register your models here.

class AccessoriesinfoAdmin(admin.ModelAdmin):
    list_display = ('image','title','compat','price','cart')

admin.site.register(Accessoriesinfo,AccessoriesinfoAdmin)