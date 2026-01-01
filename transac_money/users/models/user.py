from django.contrib.auth.models import AbstractUser
from django.db import models

from users.models.account_owner import AccountOwner
from .userstatus import UserStatus

class User(AccountOwner, AbstractUser):
    phone = models.CharField(max_length=20, unique=True)
    status = models.CharField(max_length=10, choices=UserStatus.choices, default=UserStatus.PENDING)
    gender = models.CharField(max_length=10,choices=[
            ("M", "Male"),
            ("F", "Female"),
        ],
        null=True,
        blank=True
    )
    @property
    def firstname(self):
        return self.first_name

    @property
    def lastname(self):
        return self.last_name
    
    @property
    def password_hash(self):
        return self.password

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
