from django.core.management.base import BaseCommand

from documents.models import FoundDocumentReport, LostDocumentReport


class Command(BaseCommand):
    help = 'Seed the app with demo lost and found document reports.'

    def handle(self, *args, **options):
        LostDocumentReport.objects.all().delete()
        FoundDocumentReport.objects.all().delete()

        LostDocumentReport.objects.create(
            full_name='Jane Wanjiku',
            email='jane@example.com',
            document_type='National ID',
            last_seen_location='Nairobi CBD',
            details='National ID lost near the bus station. Dark blue cover and small tear on the right side.',
        )

        LostDocumentReport.objects.create(
            full_name='Daniel Otieno',
            email='daniel@example.com',
            document_type='Student Card',
            last_seen_location='Kisumu University',
            details='Student card lost outside the library. Contains the student number 2024-7789.',
        )

        FoundDocumentReport.objects.create(
            finder_name='Asha Mwaniki',
            phone='0722334455',
            document_type='National ID',
            found_location='Nairobi CBD',
            description='Found a blue national ID card with a small tear on the right edge and the name Jane Wanjiku.',
        )

        FoundDocumentReport.objects.create(
            finder_name='Brian Kamau',
            phone='0744556677',
            document_type='Student Card',
            found_location='Kisumu Town',
            description='Found a student card in a plastic cover near the bus terminal. Name Daniel Otieno visible.',
        )

        self.stdout.write(self.style.SUCCESS('Demo records created successfully.'))
