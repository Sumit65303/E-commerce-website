from django.db import models

# Create your models here.

class Product(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    def __str__(self):
        return self.name

class UserInfo(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return self.user.username