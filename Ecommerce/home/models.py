from django.db import models

# Create your models here.
class Homeinfo(models.Model):
    title=models.CharField(max_length=300,null=True,default=None,blank=True)
    title1=models.CharField(max_length=300,null=True,default=None,blank=True)
    popup=models.ImageField(upload_to="",null=True,default=None,blank=True)
    des=models.TextField(max_length=500,null=True,default=None,blank=True)
    button=models.ImageField(upload_to="",null=True,default=None,blank=True)
    arrival=models.CharField(max_length=300,null=True,default=None,blank=True)
    returns=models.CharField(max_length=300,null=True,default=None,blank=True)
    homeimg=models.ImageField(upload_to="",null=True,default=None,blank=True)

class Slideimg(models.Model):
    id = models.AutoField(primary_key=True)
    featureimg=models.ImageField(upload_to="",null=True,default=None,blank=True)