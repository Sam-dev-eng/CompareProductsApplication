from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField()
    phone = models.IntegerField()
    updated_at = models.DateTimeField(auto_now=True)
