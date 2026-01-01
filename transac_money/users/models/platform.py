from django.db import models

from users.models.account_owner import AccountOwner

class Plateform(AccountOwner):
    name = models.CharField(max_length=100, unique=True)
    withdrawal_fee_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        
    )

    def __str__(self):
        return f"{self.name} ({self.withdrawal_fee_rate}%)"

    class Meta:
        verbose_name = "Plateforme"
        verbose_name_plural = "Plateformes"

