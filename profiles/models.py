from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Profile(models.Model):
    middle_name = models.CharField(max_length=50, null=True, blank=True)
    img = models.ImageField(upload_to='profile/', default='profile/YUI.jpg')

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    def __str__(self) -> str:
        return self.user.get_full_name()