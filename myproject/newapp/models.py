from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=100,db_index=True)
    age = models.IntegerField()
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=50,default='HR')
    salary = models.DecimalField(max_digits=10,decimal_places=2,default=30000)

    def __str__(self):
        return self.name