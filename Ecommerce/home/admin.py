from django.contrib import admin
from django.contrib.admin.sites import site
from home.models import Homeinfo,Slideimg

# Register your models here.

class HomeinfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'title1', 'popup', 'des', 'button', 'arrival', 'returns', 'homeimg')
admin.site.register(Homeinfo,HomeinfoAdmin)


class SlideimgAdmin(admin.ModelAdmin):
    list_display = ('id', 'featureimg')
admin.site.register(Slideimg,SlideimgAdmin)
