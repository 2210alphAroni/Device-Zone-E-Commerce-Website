from django.contrib import admin
from django.contrib.admin.sites import site
from contact.models import Forminfo,Contactcard,Form

# Register your models here.

class ForminfoAdmin(admin.ModelAdmin):
    list_display = (
        'getin', 'touch', 'title', 'nav1', 'slash', 'nav7',
        'name', 'email', 'mess', 'send'
    )

admin.site.register(Forminfo,ForminfoAdmin)

class ContactcardAdmin(admin.ModelAdmin):
    list_display=(
        'name', 'title'
    )

admin.site.register(Contactcard,ContactcardAdmin)

class FormAdmin(admin.ModelAdmin):
    list_display=('name','email','message','created_at')
    
admin.site.register(Form,FormAdmin)