from django.db import models

class CarbonLookup(models.Model):
    date = models.DateField()
    desription = models.CharField(max_length=50)
    index_value = models.IntegerField()