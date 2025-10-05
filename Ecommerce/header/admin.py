from django.contrib import admin
from django.contrib.admin.sites import site
from header.models import Allinfo

# Register your models here.

class AllinfoAdmin(admin.ModelAdmin):
    list_display=('title','favicon','logo1','logo2','nav1','nav2','dropdown','nav3','nav4','nav5','nav6','nav7','placeholder')

admin.site.register(Allinfo,AllinfoAdmin)
