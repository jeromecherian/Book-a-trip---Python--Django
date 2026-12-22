from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    email = models.CharField(max_length=100)
    phonenumber = models.IntegerField()
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=100)

class TourCategory(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name


class Tour(models.Model):
    
    category = models.ForeignKey(TourCategory,on_delete=models.CASCADE,related_name='tours')

    name = models.CharField(max_length=200)
    description = models.TextField()
    place = models.CharField(max_length=200)
    date = models.DateField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_seats = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name