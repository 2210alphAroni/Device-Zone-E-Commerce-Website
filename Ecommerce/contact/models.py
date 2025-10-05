from django.db import models
from django.utils import timezone

# Create your models here.

class Forminfo(models.Model):
    getin=models.CharField(max_length=200,null=True,default=None,blank=True)
    touch=models.CharField(max_length=200,null=True,default=None,blank=True)
    title=models.CharField(max_length=200,null=True,default=None,blank=True)
    nav1=models.CharField(max_length=200,null=True,default=None,blank=True)
    slash=models.CharField(max_length=200,null=True,default=None,blank=True)
    nav7=models.CharField(max_length=200,null=True,default=None,blank=True)
    name=models.CharField(max_length=200,null=True,default=None,blank=True)
    email=models.CharField(max_length=200,null=True,default=None,blank=True)
    mess=models.CharField(max_length=200,null=True,default=None,blank=True)
    send=models.CharField(max_length=200,null=True,default=None,blank=True)

class Contactcard(models.Model):
    name=models.CharField(max_length=200,null=True,default=None,blank=True)
    title=models.CharField(max_length=200,null=True,default=None,blank=True)


class Form(models.Model):
    name=models.CharField(max_length=200,null=True,default=None,blank=True)
    email=models.EmailField(max_length=200,null=True,default=None,blank=True)
    message=models.TextField(max_length=200,null=True,default=None,blank=True)
    created_at=models.DateTimeField(auto_now_add=True, null=True,blank=True)