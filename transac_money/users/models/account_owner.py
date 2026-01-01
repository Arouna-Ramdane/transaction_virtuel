from django.db import models

from users.models.time_stamp_mixin import TimeStampMixin

class AccountOwner(TimeStampMixin):

    
    class Meta:
        abstract = True