from django.db import models


DOCUMENT_TYPE_CHOICES = [
    ('National ID', 'National ID'),
    ('Passport', 'Passport'),
    ("Driver's License", "Driver's License"),
    ('Student Card', 'Student Card'),
    ('Other', 'Other'),
]


class LostDocumentReport(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    document_type = models.CharField(max_length=100, choices=DOCUMENT_TYPE_CHOICES)
    last_seen_location = models.CharField(max_length=200)
    details = models.TextField()
    image = models.ImageField(upload_to='lost_documents/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.full_name} - {self.document_type}'


class FoundDocumentReport(models.Model):
    finder_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=50)
    document_type = models.CharField(max_length=100, choices=DOCUMENT_TYPE_CHOICES)
    found_location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='found_documents/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.finder_name} - {self.document_type}'


class FeedbackSubmission(models.Model):
    FEEDBACK_TYPE_CHOICES = [
        ('Complaint', 'Complaint'),
        ('Compliment', 'Compliment'),
        ('Suggestion', 'Suggestion'),
    ]

    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    feedback_type = models.CharField(max_length=20, choices=FEEDBACK_TYPE_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.feedback_type} from {self.name}'
