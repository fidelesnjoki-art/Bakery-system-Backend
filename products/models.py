from django.db import models

from django.contrib.auth.models import User

PAYMENT_CHOICES =[
        ('CASH', 'Cash'),
        ('MPESA', 'Mpesa')
    ]
    
UNIT_CHOICES = [
        ('KG', 'Kilograms'),
        ('G', 'Grams'),
        ('L', 'Liters'),
        ('PCS', 'Pieces'),
        ('BAG', 'Bags'),
    ]
class Category(models.Model):
 name =models.CharField(max_length=100, unique=True)
 def __str__(self):
    return self.name
 
class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='KG')
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', null=True, blank=True)
    image_url = models.URLField(max_length=500, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class InventoryItem(models.Model):
    name = models.CharField(max_length=100)  
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='KG')
    quantity = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    low_stock_threshold = models.DecimalField(max_digits=10, decimal_places=2, default=5)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.quantity} {self.unit}"
    
    @property
    def is_low_stock(self):
        return self.quantity <= self.low_stock_threshold
    
class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity_sold = models.PositiveIntegerField()
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='CASH')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES, default='KG')
    sold_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sold {self.quantity_sold} x {self.product.name} on {self.sold_at.date()}"
    
    def save(self, *args, **kwargs):  
        self.total_price = self.product.price * self.quantity_sold
        super().save(*args, **kwargs)

    def __string__(self): return f"sold {self.quantity_sold} x {self.product.name}"

class Expense(models.Model):
    EXPENSE_TYPE = [
        ('rent', 'Rent'),
        ('salary', 'Salaries/Wages'),
        ('utilities', 'Utilities - Electricity, Water'),
        ('gas', 'Gas'),
        ('transport', 'Transport'),
        ('ingredients', 'Ingredients Purchase'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=100) # e.g. "KPLC Bill"
    expense_type = models.CharField(max_length=20, choices=EXPENSE_TYPE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)
    
    def __str__(self): 
        return f"{self.name} - KES {self.amount}"
    
  
class Order(models.Model):
     customer_name = models.CharField(max_length=100)
     customer_phone = models.CharField(max_length=15, blank=True, null=True)
     total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
     status = models.CharField(max_length=20, choices=[('Pending','Pending'),('Delivered','Delivered'),('Cancelled','Cancelled')], default='Pending')
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
        return f"Order {self.id} - {self.customer_name}"

class OrderItem(models.Model): # <-- MAKE SURE THIS EXISTS
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True, default=0)

    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"