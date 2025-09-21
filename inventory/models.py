
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=100, unique=True)
      
    
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)


class ProductType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    quantity = models.CharField(max_length=200, unique=True)            
    stock = models.CharField(dmax_length=200, unique=True)     
    department = models.ForeignKey(Department,on_delete=models.SET_NULL,null=True)
    product_type = models.ForeignKey(ProductType,on_delete=models.SET_NULL,null=True)

class Vendor(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=100, null=True)

class Customer(models.Model):
    name = models.CharField(max_length=200)
    contact = models.CharField(max_length=100, null=True)

class Purchase(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    vendor = models.ForeignKey(Vendor, on_delete=models.SET_NULL, null=True)
    purchased_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)


class Sale(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    sold_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)