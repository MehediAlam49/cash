# ManageCash/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    USER_TYPES = [
        ('Admin','Admin'),
        ('Guest','Guest'),
    ]
    user_type = models.CharField(choices=USER_TYPES, max_length=100, null=True,blank=True)
    def __str__(self):
        return self.username
    

class ProfileModel(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, null=True, related_name='profile')
    fullName = models.CharField(max_length=150, null=True)
    phone = models.CharField(max_length=15, null=True)
    profilePhoto = models.ImageField(upload_to='profile-photo/', null=True)

    def __str__(self):
        return self.user.username if self.user else "No User"


class AddCash(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='cash_entries')
    source = models.CharField(max_length=150)
    datetime = models.DateTimeField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['-datetime']

    def __str__(self):
        return f"{self.source} | {self.amount}"


class Expense(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='expense_entries')
    description = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    datetime = models.DateTimeField()

    class Meta:
        ordering = ['-datetime']

    def __str__(self):
        return f"{self.description} | {self.amount}"
