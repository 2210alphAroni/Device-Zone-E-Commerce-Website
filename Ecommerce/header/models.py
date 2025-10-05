from django.db import models

# Create your models here.

class Allinfo(models.Model):
    title=models.CharField(max_length=100,null=True,default=None,blank=True)
    favicon=models.ImageField(upload_to="",null=True,default=None,blank=True)
    logo1=models.CharField(max_length=100,null=True,default=None,blank=True)
    logo2=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav1=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav2=models.CharField(max_length=100,null=True,default=None,blank=True)
    dropdown=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav3=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav4=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav5=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav6=models.CharField(max_length=100,null=True,default=None,blank=True)
    nav7=models.CharField(max_length=100,null=True,default=None,blank=True)
    placeholder=models.CharField(max_length=100,null=True,default=None,blank=True)