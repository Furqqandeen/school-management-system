from django.db import models

# Create your models here.

class Sample(models.Model):
    age=models.IntegerField(default=18)
    price=models.FloatField(null=True)
    weight=models.DecimalField(max_digits=3,decimal_places=2)
    
    name=models.CharField( max_length=50)
    
    feedback=models.TextField()
    
    birthdate=models.DateField(auto_now=True)
    birthtime=models.TimeField()
    birthdatetime=models.DateTimeField()