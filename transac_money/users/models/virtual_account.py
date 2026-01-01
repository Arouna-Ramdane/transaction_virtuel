from django.db import models

from users.models.platform import Plateform
from users.models.time_stamp_mixin import TimeStampMixin
from .user import User


class VirtualAccount(TimeStampMixin):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    plateform = models.OneToOneField(
        Plateform,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    balance = models.BigIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        if self.user:
            return f"Account {self.user.username}"
        return "Platform Account"
