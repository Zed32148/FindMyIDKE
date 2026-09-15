from django.contrib import admin

from .models import MatchingResult


@admin.register(MatchingResult)
class MatchingResultAdmin(admin.ModelAdmin):
    list_display = ('lost_report', 'found_report', 'score', 'created_at')
    ordering = ('-score',)
    search_fields = ('lost_report__full_name', 'found_report__finder_name')
