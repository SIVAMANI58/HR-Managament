from django.contrib.auth.models import User
from django.db import models
class Student (models.Model):
    user=models.ForeignKey(User, on_delete=models.PROTECT)
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100,unique=True)
    education=models.CharField(max_length=100)
    course=models.CharField(max_length=100)
    admission_date=models.DateField(auto_now_add=True)
    paid_fee=models.DecimalField(decimal_places=2, max_digits=7)
    total_fee=models.DecimalField(decimal_places=2, max_digits=7)


    def __str__(self):
        return self.name


    class Meta:
        db_table = 'student'


# Create your models here.
