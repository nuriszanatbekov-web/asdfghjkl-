from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=55)
    content = models.TextField()
    price = models.IntegerField()
    create_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



