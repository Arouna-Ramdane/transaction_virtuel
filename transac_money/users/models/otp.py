from datetime import timezone
from django.db import models

from users.models.time_stamp_mixin import TimeStampMixin
from users.models.user import User


class OTP(TimeStampMixin):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    is_expire = models.BooleanField(default=False)
    expire_at = models.DateTimeField()

    def is_valid(self):
        return not self.is_expire and timezone.now() < self.expire_at

    def __str__(self):
        return f"OTP for {self.user.email}"
