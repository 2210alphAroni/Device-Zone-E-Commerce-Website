from django.contrib import admin
from django.contrib.admin.sites import site
from about.models import Introinfo,Team,Testimonial,Timeline


class IntroinfoAdmin(admin.ModelAdmin):
    list_display = (
        'nav1', 'slash', 'nav2', 'title', 'des',
        'title1', 'des1', 'img', 'title2', 'title3',
        'title4', 'title5', 'title6'
    )
admin.site.register(Introinfo,IntroinfoAdmin)


class TimelineAdmin(admin.ModelAdmin):
    list_display = ('year', 'title')
admin.site.register(Timeline,TimelineAdmin)

class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'img')  
admin.site.register(Team,TeamAdmin)

class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('title', 'designation')
admin.site.register(Testimonial,TestimonialAdmin)
