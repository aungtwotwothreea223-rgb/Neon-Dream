from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='uploads/')
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='uploads/')
    parent = models.ForeignKey(Category,on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    
