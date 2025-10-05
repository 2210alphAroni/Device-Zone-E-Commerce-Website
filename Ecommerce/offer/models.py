from django.db import models

# Create your models here.

class Offerinfo(models.Model):
    ribbon=models.CharField(max_length=40,null=True,default=None,blank=True)
    image=models.ImageField(upload_to="",null=True,default=None,blank=True)
    title=models.CharField(max_length=300,null=True,default=None,blank=True)
    compat=models.CharField(max_length=500,null=True,default=None,blank=True)
    price1 = models.DecimalField(max_digits=10, decimal_places=2)
    price2 = models.DecimalField(max_digits=10, decimal_places=2)
    btn= models.CharField(max_length=200,null=True, default=None,blank=True)
    offer_note=models.CharField(max_length=10000,null=True,default=None,blank=True)
