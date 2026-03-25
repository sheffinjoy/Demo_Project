from django.db import models

# Create your models here.
class Destination(models.Model):
    img = models.ImageField(upload_to='uploads/')
    name = models.CharField(max_length=100)

def __str__(self):
    return self.name