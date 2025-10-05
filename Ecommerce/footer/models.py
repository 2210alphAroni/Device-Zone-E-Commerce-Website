from django.db import models

# Create your models here.

class Info(models.Model):
    logo1=models.CharField(max_length=100,null=True,default=None,blank=True)
    logo2=models.CharField(max_length=100,null=True,default=None,blank=True)
    title=models.CharField(max_length=250,null=True,default=None,blank=True)
    copyright=models.CharField(max_length=250,null=True,default=None,blank=True)
    arrow=models.CharField(max_length=100,null=True,default=None,blank=True)
    name1=models.CharField(max_length=100,null=True,default=None,blank=True)
    name2=models.CharField(max_length=100,null=True,default=None,blank=True)
    name3=models.CharField(max_length=100,null=True,default=None,blank=True)
    name4=models.CharField(max_length=100,null=True,default=None,blank=True)
    name5=models.CharField(max_length=100,null=True,default=None,blank=True)

    n1=models.CharField(max_length=100,null=True,default=None,blank=True)
    n2=models.CharField(max_length=100,null=True,default=None,blank=True)
    n3=models.CharField(max_length=100,null=True,default=None,blank=True)
    n4=models.CharField(max_length=100,null=True,default=None,blank=True)
    n5=models.CharField(max_length=100,null=True,default=None,blank=True)
    n6=models.CharField(max_length=100,null=True,default=None,blank=True)
    n7=models.CharField(max_length=100,null=True,default=None,blank=True)
    n8=models.CharField(max_length=100,null=True,default=None,blank=True)
    n9=models.CharField(max_length=100,null=True,default=None,blank=True)

    l1=models.CharField(max_length=100,null=True,default=None,blank=True)
    l2=models.CharField(max_length=100,null=True,default=None,blank=True)
    l3=models.CharField(max_length=100,null=True,default=None,blank=True)

    email=models.EmailField(max_length=250,null=True,default=None,blank=True)
    number=models.CharField(max_length=250,null=True,default=None,blank=True)
    addr=models.CharField(max_length=250,null=True,default=None,blank=True)