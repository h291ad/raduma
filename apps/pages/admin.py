from django.contrib import admin

from .models import ContactSubmission, DownloadItem, FAQEntry


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "email", "submitted_at", "is_read")
    list_filter = ("is_read", "submitted_at")
    search_fields = ("name", "title", "description", "email")
    list_editable = ("is_read",)
    readonly_fields = ("name", "title", "description", "email", "submitted_at")
    fieldsets = (
        (None, {"fields": ("name", "title", "email", "description")}),
        ("Meta", {"fields": ("submitted_at", "is_read")}),
    )


@admin.register(FAQEntry)
class FAQEntryAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("question", "answer")
    list_editable = ("order", "is_active")
    fieldsets = (
        (None, {"fields": ("question",)}),
        ("Answer", {"fields": ("answer_format", "answer")}),
        ("Settings", {"fields": ("order", "is_active")}),
    )


@admin.register(DownloadItem)
class DownloadItemAdmin(admin.ModelAdmin):
    list_display = ("name", "platform", "version", "is_active", "order")
    list_filter = ("platform", "is_active")
    search_fields = ("name", "description")
    list_editable = ("order", "is_active")
    fieldsets = (
        (None, {"fields": ("name", "platform", "version", "download_url", "description")}),
        ("Settings", {"fields": ("order", "is_active")}),
    )
