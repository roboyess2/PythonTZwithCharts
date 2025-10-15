from django.db import models

# Create your models here.

class Clients_info(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    
class Payment(models.Model):
    payer =  models.ForeignKey(Clients_info, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2,blank=False)
    percent = models.IntegerField()
    pay_date = models.DateField()