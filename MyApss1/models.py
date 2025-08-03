from django.db import models

# Create your models here.
class contactInfo(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=100)
    class Meta:
        abstract = True

class student(contactInfo):
    roll_no = models.IntegerField()
    marks = models.IntegerField()
class teacher(contactInfo):
    subject = models.CharField(max_length=100)
    salary = models.IntegerField()

class BasicModel(models.Model):
    f1 = models.CharField(max_length=100)
    f2 = models.CharField(max_length=100)
    f3 = models.CharField(max_length=100)

class StandardModel(BasicModel):
    f4 = models.CharField(max_length=100)
    f5 = models.CharField(max_length=100)





