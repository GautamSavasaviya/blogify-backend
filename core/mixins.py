"""
Reusable Django model mixins.

Rules followed:
- Mixins do NOT inherit models.Model
- Mixins are inherited by concrete models
- No standalone database tables
- Single responsibility per mixin
"""

import uuid
from django.conf import settings
from django.db import models
from django.utils import timezone


# -------------------------------------------------------------------
# UUID / Public Identifier
# -------------------------------------------------------------------
class UUIDMixin:
    """
    Adds a UUID field for public-safe identification.
    """
    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        db_index=True
    )


# -------------------------------------------------------------------
# Timestamp (Created / Updated)
# -------------------------------------------------------------------
class TimeStampMixin:
    """
    Tracks record creation and modification time.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


# -------------------------------------------------------------------
# Active / Inactive State
# -------------------------------------------------------------------
class ActiveStatusMixin:
    """
    Enables or disables a record without deleting it.
    """
    is_active = models.BooleanField(default=True)


# -------------------------------------------------------------------
# Soft Delete
# -------------------------------------------------------------------
class SoftDeleteMixin:
    """
    Soft delete support (logical delete).
    """
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save(update_fields=["is_deleted", "deleted_at"])


# -------------------------------------------------------------------
# Ownership
# -------------------------------------------------------------------
class OwnerMixin:
    """
    Links a record to its owner (creator).
    """
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="%(class)s_owned"
    )


# -------------------------------------------------------------------
# Audit Trail
# -------------------------------------------------------------------
class AuditMixin:
    """
    Tracks who created and last updated a record.
    """
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="%(class)s_created"
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="%(class)s_updated"
    )


# -------------------------------------------------------------------
# Ordering / Priority
# -------------------------------------------------------------------
class OrderingMixin:
    """
    Adds manual ordering capability.
    """
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]


# -------------------------------------------------------------------
# Publish Lifecycle
# -------------------------------------------------------------------
class PublishStateMixin:
    """
    Handles publish / unpublish lifecycle.
    """
    is_published = models.BooleanField(default=False)
    published_at = models.DateTimeField(null=True, blank=True)

    def publish(self):
        self.is_published = True
        self.published_at = timezone.now()
        self.save(update_fields=["is_published", "published_at"])

    def unpublish(self):
        self.is_published = False
        self.published_at = None
        self.save(update_fields=["is_published", "published_at"])


# -------------------------------------------------------------------
# Slug Support
# -------------------------------------------------------------------
class SlugMixin:
    """
    Adds slug field for SEO-friendly URLs.
    """
    slug = models.SlugField(max_length=255, unique=True, db_index=True)
