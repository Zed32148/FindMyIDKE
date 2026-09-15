from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    phone_number = models.CharField(max_length=30, blank=True)
    profile_type = models.CharField(max_length=50, default='user')

    def __str__(self):
        return self.username
