import uuid
from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from django.contrib.auth import get_user_model

User = get_user_model()


# ---------------------------------------------------------------------
# Time & Identity Mixins
# ---------------------------------------------------------------------


class TimeMixin:
    """
    Adds created_at and updated_at timestamps
    """

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class UUIDMixin:
    """
    Adds UUID field for public references
    """

    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)


# ---------------------------------------------------------------------
# State & Lifecycle Mixins
# ---------------------------------------------------------------------


class ActiveMixin:
    """
    Controls active/inactive state
    """

    is_active = models.BooleanField(default=True)



class SoftDeleteMixin:
    """
    Soft delete instead of hard delete
    """

    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)


    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])


# ---------------------------------------------------------------------
# Audit Mixins
# ---------------------------------------------------------------------


class CreatedByMixin:
    """
    Tracks object creator
    """

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="created_%(class)s_set",
    )


class UpdatedByMixin:
    """
    Tracks last modifier
    """

    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="updated_%(class)s_set",
    )

