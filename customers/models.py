from typing import Iterable
from django.db import models
from django.contrib.auth.models import User
from datetime import date

# Create your models here.

class Customer(models.Model):
    gender = models.CharField(choices=[("female", "female"), ("male", "male")])
    birthday = models.DateField(null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='is_customer')

    def save(self, *args, **kwargs):
        if self.birthday and self.age is None:
            today = date.today()
            calculated_age = today.year - self.birthday.year

            if (today.month, today.day) < (self.birthday.month, self.birthday.day):
                calculated_age -= 1

            self.age = calculated_age

        return super().save(*args, **kwargs)
    
    def __str__(self) -> str:
        return self.user.get_full_name()