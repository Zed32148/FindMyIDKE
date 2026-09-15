from django.test import TestCase

from .forms import FeedbackForm, FoundDocumentForm, LostDocumentForm
from .models import FeedbackSubmission, FoundDocumentReport, LostDocumentReport


class DocumentReportTests(TestCase):
    def test_lost_report_can_be_created(self):
        report = LostDocumentReport.objects.create(
            full_name='Jane Doe',
            email='jane@example.com',
            document_type='National ID',
            last_seen_location='CBD',
            details='Lost near the station.',
        )

        self.assertEqual(report.document_type, 'National ID')
        self.assertTrue(report.pk)

    def test_found_report_can_be_created(self):
        report = FoundDocumentReport.objects.create(
            finder_name='John Smith',
            phone='0712345678',
            document_type='Passport',
            found_location='Westlands',
            description='Blue passport with a small tear.',
        )

        self.assertEqual(report.document_type, 'Passport')
        self.assertTrue(report.pk)

    def test_document_type_fields_have_dropdown_choices(self):
        lost_form = LostDocumentForm()
        found_form = FoundDocumentForm()

        self.assertIn('National ID', [label for value, label in lost_form.fields['document_type'].choices])
        self.assertIn('Passport', [label for value, label in found_form.fields['document_type'].choices])

    def test_feedback_form_is_available_and_saves_submission(self):
        response = self.client.post('/help-center/', {
            'name': 'Boaz Nyariki',
            'email': 'boaz@example.com',
            'phone': '0712345678',
            'feedback_type': 'Compliment',
            'message': 'The app is easy to use.',
        })

        self.assertRedirects(response, '/help-center/')
        self.assertTrue(FeedbackSubmission.objects.filter(email='boaz@example.com').exists())
        self.assertIn('Complaint', [label for value, label in FeedbackForm().fields['feedback_type'].choices])
