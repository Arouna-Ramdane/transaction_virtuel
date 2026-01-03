from django.db import models
import uuid

from users.models.virtual_account import VirtualAccount
from users.models.transaction_status import TransactionStatus
from users.models.type_transaction import TypeTransaction
from users.models.time_stamp_mixin import TimeStampMixin




class Transaction(TimeStampMixin):
    reference = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    sender_account = models.ForeignKey(
        VirtualAccount,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="sent_transactions"
    )

    receiver_account = models.ForeignKey(
        VirtualAccount,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="received_transactions"
    )

    type = models.CharField(
        max_length=20,
        choices=TypeTransaction.choices
    )

    amount = models.BigIntegerField()
    fee = models.BigIntegerField(default=0)
    net_amount = models.BigIntegerField()

    status = models.CharField(
        max_length=10,
        choices=TransactionStatus.choices,
        default=TransactionStatus.PENDING
    )

    def __str__(self):
        return f"{self.type} - {self.reference}"
