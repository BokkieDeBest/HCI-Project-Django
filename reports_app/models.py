import secrets

from django.conf import settings
from django.db import models
from django.utils import timezone


class Report(models.Model):
    class Category(models.TextChoices):
        WATER = "water", "Water & sanitation"
        ROADS = "roads", "Roads & pavements"
        WASTE = "waste", "Waste & dumping"
        ELECTRICITY = "electricity", "Electricity & street lights"
        PARKS = "parks", "Parks & public spaces"
        OTHER = "other", "Other"

    class Status(models.TextChoices):
        LOGGED = "logged", "Logged"
        IN_PROGRESS = "in_progress", "In progress"
        RESOLVED = "resolved", "Resolved"

    reference_number = models.CharField(max_length=32, unique=True, editable=False, blank=True)
    category = models.CharField(max_length=32, choices=Category.choices, default=Category.OTHER)
    description = models.TextField()
    location = models.CharField(max_length=255, help_text="Street, suburb, or landmark")
    ward_number = models.CharField(max_length=32, blank=True)
    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.LOGGED,
    )
    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reports",
    )
    upvotes = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-upvotes", "-created_at"]

    def __str__(self):
        return f"{self.reference_number or 'new'} — {self.get_category_display()}"

    def save(self, *args, **kwargs):
        if not self.reference_number:
            suffix = secrets.token_hex(3).upper()
            self.reference_number = f"FMC-{timezone.now().year}-{suffix}"
        super().save(*args, **kwargs)

    def status_index(self):
        order = [self.Status.LOGGED, self.Status.IN_PROGRESS, self.Status.RESOLVED]
        try:
            return order.index(self.status)
        except ValueError:
            return 0
