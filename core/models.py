from django.db import models
from core.mixins import TimeStampMixin, SoftDeleteMixin, SlugMixin
from django.utils.text import slugify

class Tag(TimeStampMixin, SoftDeleteMixin, SlugMixin, models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Tag.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name