from django.db import models

# Create your models here.
class Tasks(models.Model):
    task=models.CharField(max_length=50)
    completed=models.BooleanField(default=False)

    def __str__(self):
        return self.task

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    course = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    