from django.db import models

# Create your models here.

class Smartphoneinfo(models.Model):
    fimg=models.ImageField(upload_to="",null=True,default=None,blank=True)
    bimg=models.ImageField(upload_to="",null=True,default=None,blank=True)
    name = models.CharField(max_length=200,null=True, default=None,blank=True)
    title= models.CharField(max_length=200,null=True, default=None,blank=True)
    size= models.CharField(max_length=200,null=True, default=None,blank=True)
    option= models.CharField(max_length=200,null=True, default=None,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cart= models.CharField(max_length=200,null=True, default=None,blank=True)