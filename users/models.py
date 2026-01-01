from django.db import models
from django.contrib.auth import get_user_model
from core.mixins import UUIDMixin, TimeStampMixin, ActiveStatusMixin, SoftDeleteMixin

# Create your models here.

User = get_user_model()


class UserProfile(
    UUIDMixin, 
    ActiveStatusMixin, 
    TimeStampMixin, 
    SoftDeleteMixin,
):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="user_profile")
    display_name = models.CharField(max_length=150)
    bio = models.TextField(blank=True, null=True)
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    cover_image = models.ImageField(upload_to="cover_images/", blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    profession = models.CharField(max_length=100, blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
        ordering = ["user__username"]
