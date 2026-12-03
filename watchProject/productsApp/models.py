from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Watch(models.Model):
  watch_name = models.CharField(max_length=100)
  price = models.FloatField()
  material = models.CharField(max_length=100)
  warranty = models.IntegerField()
  description = models.TextField(default="No description")
  watch_image = models.ImageField(upload_to="media")


class CartModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Watch, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.watch_name} ({self.quantity})"

    def total_price(self):
        return self.product.price * self.quantity

    class Meta:
        # Prevents the same user from having multiple rows for the same watch
        unique_together = ('user', 'product')

class OrderModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='Pending')

class OrderItem(models.Model):
    order = models.ForeignKey(OrderModel, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Watch, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2) # Store price at time of purchase
    quantity = models.PositiveIntegerField()


