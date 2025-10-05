from django.db import models

# Create your models here.

class Accessoriesinfo(models.Model):
    image=models.ImageField(upload_to="",null=True,default=None,blank=True)
    title=models.CharField(max_length=300,null=True,default=None,blank=True)
    compat=models.CharField(max_length=500,null=True,default=None,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cart= models.CharField(max_length=200,null=True, default=None,blank=True)