from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    ROLE_CHOICES = (
        (0, 'Admin'),
        (1, 'Manager'),
        (2, 'Employee'),
    )

    age = models.PositiveIntegerField(default=18)
    role = models.IntegerField(choices=ROLE_CHOICES, default=2)

    def __str__(self):
        return self.username
