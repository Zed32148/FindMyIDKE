from django import forms

from .models import FeedbackSubmission, FoundDocumentReport, LostDocumentReport


class LostDocumentForm(forms.ModelForm):
    class Meta:
        model = LostDocumentReport
        fields = ['full_name', 'email', 'document_type', 'last_seen_location', 'details', 'image']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
            'document_type': forms.Select(attrs={'class': 'form-control'}),
            'last_seen_location': forms.TextInput(attrs={'placeholder': 'e.g. Nairobi, CBD'}),
            'details': forms.Textarea(attrs={'placeholder': 'Describe the missing document and where it was last seen.'}),
            'image': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }


class FoundDocumentForm(forms.ModelForm):
    class Meta:
        model = FoundDocumentReport
        fields = ['finder_name', 'phone', 'document_type', 'found_location', 'description', 'image']
        widgets = {
            'finder_name': forms.TextInput(attrs={'placeholder': 'Your full name'}),
            'phone': forms.TextInput(attrs={'placeholder': '0712 345 678'}),
            'document_type': forms.Select(attrs={'class': 'form-control'}),
            'found_location': forms.TextInput(attrs={'placeholder': 'e.g. Nakuru bus stop'}),
            'description': forms.Textarea(attrs={'placeholder': 'Describe the found document and any identifying features.'}),
            'image': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = FeedbackSubmission
        fields = ['name', 'email', 'phone', 'feedback_type', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Optional phone number'}),
            'feedback_type': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'placeholder': 'Tell us about your experience.'}),
        }
