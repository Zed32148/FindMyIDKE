from django.core.management import call_command
from django.test import TestCase

from documents.models import FoundDocumentReport, LostDocumentReport
from matching.services import calculate_match_score


class MatchingSeedTests(TestCase):
    def test_demo_data_seed_creates_reports(self):
        call_command('seed_demo_data')

        self.assertTrue(LostDocumentReport.objects.exists())
        self.assertTrue(FoundDocumentReport.objects.exists())
        self.assertGreaterEqual(LostDocumentReport.objects.count(), 2)
        self.assertGreaterEqual(FoundDocumentReport.objects.count(), 2)

    def test_match_score_is_high_for_same_document_and_keywords(self):
        lost = LostDocumentReport.objects.create(
            full_name='Jane Wanjiku',
            email='jane@example.com',
            document_type='National ID',
            last_seen_location='Nairobi CBD',
            details='Dark blue Document with a tear on the right edge and name Jane Wanjiku.',
        )
        found = FoundDocumentReport.objects.create(
            finder_name='Asha',
            phone='0712345678',
            document_type='National ID',
            found_location='Nairobi CBD',
            description='Blue national ID with a tear on the right edge and name Jane Wanjiku.',
        )

        score = calculate_match_score(lost, found)

        self.assertGreater(score, 0.75)

    def test_admin_dashboard_renders(self):
        response = self.client.get('/admin-dashboard/')

        self.assertEqual(response.status_code, 200)
