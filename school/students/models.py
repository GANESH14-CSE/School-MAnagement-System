from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(null=True)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    total_fees = models.IntegerField()
    paid_fees = models.IntegerField()
    standard = models.CharField(max_length=10, null=True)

    
    @property
    def balance_fees(self):
        return self.total_fees - self.paid_fees

    def __str__(self):
        return self.name


class StandardFees(models.Model):
    standard = models.CharField(max_length=10)
    fees = models.IntegerField()

    def __str__(self):
        return self.standard