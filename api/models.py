from django.db import models


# Create your models here.

class Category(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100,null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
            db_table ="categories"


class Product(models.Model):
    id = models.AutoField(primary_key=True)
    category= models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=100, null=False,blank=False)
    description = models.TextField(null=False,blank=False)
    price = models.IntegerField(null=False,blank=False)
    image = models.ImageField(null=False,blank=False,upload_to="uploads/products")
    created_at = models.DateTimeField(auto_now_add=True)


    class Meta:
        db_table ="produits"