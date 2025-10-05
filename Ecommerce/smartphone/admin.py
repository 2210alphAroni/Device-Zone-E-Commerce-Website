from django.contrib import admin
from django.contrib.admin.sites import site
from smartphone.models import Smartphoneinfo

# Register your models here.

class SmartphoneinfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'size', 'option', 'price', 'cart', 'fimg', 'bimg')

admin.site.register(Smartphoneinfo,SmartphoneinfoAdmin)