from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


def user_profile_photo_path(instance, filename):
    return f"profile_photos/user_{instance.user.id}/{filename}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    phone = models.CharField(max_length=20, blank=True, null=True)
    bio = models.TextField(max_length=255, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    photo = models.ImageField(
        upload_to=user_profile_photo_path,
        default='defaults/profile.png',
        blank=True
    )

    def __str__(self):
        return f"{self.user.username}'s Profile"


# Auto create profile when new user is created
@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
    else:
        instance.profile.save()
