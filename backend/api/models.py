from django.db import models

class Claim(models.Model):
    name = models.CharField(max_length=100)
    amount = models.FloatField()
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return self.name
