from django.contrib import admin

from .models import FeedbackSubmission, FoundDocumentReport, LostDocumentReport


@admin.register(FeedbackSubmission)
class FeedbackSubmissionAdmin(admin.ModelAdmin):
    list_display = ('name', 'feedback_type', 'email', 'created_at')
    search_fields = ('name', 'email', 'phone', 'message')
    list_filter = ('feedback_type', 'created_at')


@admin.register(LostDocumentReport)
class LostDocumentReportAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'document_type', 'last_seen_location', 'created_at')
    search_fields = ('full_name', 'document_type', 'last_seen_location', 'email')
    list_filter = ('document_type', 'created_at')


@admin.register(FoundDocumentReport)
class FoundDocumentReportAdmin(admin.ModelAdmin):
    list_display = ('finder_name', 'document_type', 'found_location', 'created_at')
    search_fields = ('finder_name', 'document_type', 'found_location', 'phone')
    list_filter = ('document_type', 'created_at')
