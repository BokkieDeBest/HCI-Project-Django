from django.contrib import admin

from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = (
        "reference_number",
        "category",
        "status",
        "location",
        "reporter",
        "upvotes",
        "created_at",
    )
    list_filter = ("status", "category")
    search_fields = ("reference_number", "description", "location")
    readonly_fields = ("reference_number", "created_at", "updated_at")
