from django.contrib import admin
from django.contrib.admin.sites import site
from arrival.models import Arrivalinfo

# Register your models here.

class ArrivalinfoAdmin(admin.ModelAdmin):
    list_display = ('image','title','compat','price','cart')

admin.site.register(Arrivalinfo,ArrivalinfoAdmin)
