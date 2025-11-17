from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='uploads/')
    description = models.CharField(blank=True, max_length=255)

class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='uploads/')
    parent = models.ForeignKey(Category,on_delete=models.CASCADE)
    description = models.CharField(blank=True, max_length=255)
