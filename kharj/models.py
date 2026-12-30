from django.db import models

class Expense(models.Model):
    title=models.CharField(max_length=150)
    amount=models.IntegerField()
    category=models.CharField(max_length=100,default='other')
    def __str__(self):
        return self.title

# Create your models here.
