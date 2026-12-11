from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    email = models.CharField(max_length=100)
    phonenumber = models.IntegerField()
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=100)