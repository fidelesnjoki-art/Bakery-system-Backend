from django.db import models

from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('BREAD', 'Bread'),
        ('CAKE', 'Cake'),
        ('FLOUR', 'Flour'),
        ('OTHER', 'Other'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='OTHER')
    quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class InventoryItem(models.Model):
    UNIT_CHOICES = [
        ('KG', 'Kilograms'),
        ('G', 'Grams'),
        ('L', 'Liters'),
        ('PCS', 'Pieces'),
        ('BAG', 'Bags'),
    ]
    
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
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    sold_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sold {self.quantity_sold} x {self.product.name} on {self.sold_at.date()}"
    
    def save(self, *args, **kwargs):  
        self.total_price = self.product.price * self.quantity_sold
        
        is_new = self.pk is None
    
        super().save(*args, **kwargs)
        
        if is_new:
            for recipe_item in self.product.recipe_ingredients.all():  
                total_needed = recipe_item.quantity_required * self.quantity_sold 
                inventory = recipe_item.ingredient
                inventory.quantity -= total_needed
                inventory.save()


    class RecipeIngredient(models.Model):
        product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='recipe_ingredients')
        ingredient = models.ForeignKey(InventoryItem, on_delete=models.CASCADE, related_name='used_in_recipes')
        quantity_required = models.DecimalField(max_digits=10, decimal_places=2)

    def _str_(self):
        return f"{self.quantity_required} {self.ingredient.unit} of {self.ingredient.name} for 1 {self.product.name}"