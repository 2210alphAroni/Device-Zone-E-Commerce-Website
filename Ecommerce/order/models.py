from django.db import models
import json

# Create your models here.

class Order(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    cart_data = models.TextField()  # store as JSON string
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def get_cart_items(self):
        """Return cart as Python list/dict"""
        return json.loads(self.cart_data)



