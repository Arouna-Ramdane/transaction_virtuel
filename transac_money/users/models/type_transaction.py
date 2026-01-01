from django.db import models


class TypeTransaction(models.TextChoices):
    DEPOSIT = "DEPOSIT", "Deposit"
    TRANSFER = "TRANSFER", "Transfer"
    WITHDRAWAL = "WITHDRAWAL", "Withdrawal"
    FEE = "FEE", "Fee"
