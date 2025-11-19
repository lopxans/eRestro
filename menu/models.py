from django.db import models
from django.utils import timezone

ITEM_CHOICES = [
    ('momo', 'Momo'),
    ('chowmein', 'Chowmein'),
    ('pizza', 'Pizza'),
    ('burger', 'Burger'),
]

class MenuItem(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    image = models.ImageField(upload_to="menu/")
    description = models.TextField(blank=True, null=True)

    item_type = models.CharField(
        max_length=50,
        choices=ITEM_CHOICES,
        default='momo'
    )

    # Soft delete
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)

    # Time stamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Soft Delete Method
    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save()

    # Restore method
    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save()

    def __str__(self):
        return self.name
