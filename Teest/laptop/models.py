from django.db import models

class laptop(models.Model):
    brand = models.CharField(max_length=55)
    model = models.CharField(max_length=55)
    GB = models.DateTimeField()
    color = models.CharField(max_length=55)
    price = models.IntegerField()
