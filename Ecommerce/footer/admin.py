from django.contrib import admin
from django.contrib.admin.sites import site
from footer.models import Info

# Register your models here.

class InfoAdmin(admin.ModelAdmin):
    list_display=('logo1', 'logo2', 'title', 'copyright', 'arrow',
        'name1', 'name2', 'name3', 'name4', 'name5',
        'n1', 'n2', 'n3', 'n4', 'n5', 'n6', 'n7', 'n8', 'n9',
        'l1', 'l2', 'l3','email', 'number', 'addr')
admin.site.register(Info,InfoAdmin)