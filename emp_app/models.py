from django.db import models

# Create your models here.
class department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class role(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

   
   
class Employee(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    role = models.ForeignKey(role, on_delete=models.CASCADE)
    phone= models.CharField(max_length=15, blank=True, null=True)
    hire_date = models.DateField()

    def __str__(self):
        return self.name
