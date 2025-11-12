from django.db import models

class Phone(models.Model):
    name = models.CharField(max_length=55)
    content = models.TextField()
    GB = models.FloatField()
    color = models.CharField(max_length=5)
    image = models.ImageField(upload_to='phones')

    def __str__(self):
        return self.name