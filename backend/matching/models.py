from django.db import models

from documents.models import FoundDocumentReport, LostDocumentReport


class MatchingResult(models.Model):
    lost_report = models.ForeignKey(LostDocumentReport, on_delete=models.CASCADE, related_name='matches')
    found_report = models.ForeignKey(FoundDocumentReport, on_delete=models.CASCADE, related_name='matches')
    score = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.lost_report} matched with {self.found_report}'
