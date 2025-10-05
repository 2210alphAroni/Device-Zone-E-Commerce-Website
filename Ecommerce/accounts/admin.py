from django.contrib import admin
from django.contrib.auth.models import User
from accounts.models import Profile


class ProfileAdmin(admin.ModelAdmin):
    list_display=('user','phone','address')
admin.site.register(Profile,ProfileAdmin)
