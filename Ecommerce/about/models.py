from django.db import models

# Create your models here.

class Introinfo(models.Model):
    nav1=models.CharField(max_length=200,null=True,default=None,blank=True)
    slash=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav2=models.CharField(max_length=200,null=True,default=None,blank=True)
    title=models.CharField(max_length=200,null=True,default=None,blank=True)
    des=models.TextField(max_length=200,null=True,default=None,blank=True)
    title1=models.CharField(max_length=200,null=True,default=None,blank=True)
    des1=models.TextField(max_length=200,null=True,default=None,blank=True)
    img=models.ImageField(upload_to="",null=True,default=None,blank=True)
    title2=models.CharField(max_length=200,null=True,default=None,blank=True)
    title3=models.CharField(max_length=200,null=True,default=None,blank=True)
    title4=models.CharField(max_length=200,null=True,default=None,blank=True)
    title5=models.CharField(max_length=200,null=True,default=None,blank=True)
    title6=models.CharField(max_length=200,null=True,default=None,blank=True)

class Timeline(models.Model):
    year=models.CharField(max_length=200,null=True,default=None,blank=True)
    title=models.CharField(max_length=200,null=True,default=None,blank=True)

class Team(models.Model):
    img=models.ImageField(upload_to="",null=True,default=None,blank=True)
    name=models.CharField(max_length=200,null=True,default=None,blank=True)
    position=models.CharField(max_length=200,null=True,default=None,blank=True)

class Testimonial(models.Model):
    title=models.CharField(max_length=200,null=True,default=None,blank=True)
    designation=models.CharField(max_length=200,null=True,default=None,blank=True)