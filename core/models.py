from django.db import models


class ModelBase(models.Model):
    """
    Abstract base model that includes common fields and mixins.
    """

    class Meta:
        abstract = True