from datetime import datetime

from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Resturant(models.Model):
    class TypeOfChoicesOfResturants(models.TextChoices):
        VEG = 'VEG', 'Vegetarian'
        NON_VEG = 'NON_VEG', 'Non-Vegetarian'
        VEGAN = 'VEGAN', 'Vegan'
    name = models.CharField(max_length=100)
    website = models.URLField(default='', blank=True)
    date_of_opened=models.DateField(default=datetime.now())
    logitude=models.FloatField(default=0.0)
    latitude=models.FloatField(default=0.0)
    type_of_resturant=models.CharField(max_length=20,choices=TypeOfChoicesOfResturants.choices,default=TypeOfChoicesOfResturants.VEGAN)
    
    def __str__(self):
        return self.name
      
class Rating(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='user_ratings')
    resturant=models.ForeignKey(Resturant,on_delete=models.CASCADE,related_name='ratings')
    rating=models.SmallIntegerField(default=0)
    
    def __str__(self):
        return f"Rating {self.rating} for {self.resturant.name}"

class Sale(models.Model):
    resturant=models.ForeignKey(Resturant,on_delete=models.CASCADE,related_name='sales')
    amount=models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    datetime=models.DateTimeField(default=datetime.now)
    
    def __str__(self):  
        return 'Sale of ${} at {} for {}'.format(self.amount, self.datetime.strftime("%Y-%m-%d %H:%M:%S"), self.resturant.name)