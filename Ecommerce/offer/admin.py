from django.contrib import admin
from django.contrib.admin.sites import site
from offer.models import Offerinfo

# Register your models here.

class OfferinfoAdmin(admin.ModelAdmin):
    list_display = ('ribbon','image','title','compat','price1','price2','btn','offer_note')

admin.site.register(Offerinfo,OfferinfoAdmin)
