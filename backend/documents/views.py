from django.contrib import messages
from django.db.models import Q
from django.shortcuts import redirect
from django.views.generic import CreateView, ListView

from .forms import FeedbackForm, FoundDocumentForm, LostDocumentForm
from .models import FoundDocumentReport, LostDocumentReport


class LostDocumentCreateView(CreateView):
    model = LostDocumentReport
    form_class = LostDocumentForm
    template_name = 'report-lost.html'
    success_url = '/report-lost/'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Your lost document report was submitted successfully.')
        return redirect(self.success_url)


class FoundDocumentCreateView(CreateView):
    model = FoundDocumentReport
    form_class = FoundDocumentForm
    template_name = 'report-found.html'
    success_url = '/report-found/'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Your found document report was submitted successfully.')
        return redirect(self.success_url)


class FeedbackCreateView(CreateView):
    form_class = FeedbackForm
    template_name = 'help-center.html'
    success_url = '/help-center/'

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Thank you. Your feedback has been received.')
        return redirect(self.success_url)


class SearchDocumentListView(ListView):
    model = LostDocumentReport
    template_name = 'search.html'
    context_object_name = 'lost_reports'

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        queryset = LostDocumentReport.objects.all().order_by('-created_at')
        if query:
            queryset = queryset.filter(
                Q(full_name__icontains=query)
                | Q(email__icontains=query)
                | Q(document_type__icontains=query)
                | Q(last_seen_location__icontains=query)
                | Q(details__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q', '').strip()
        found_reports = FoundDocumentReport.objects.all().order_by('-created_at')
        if query:
            found_reports = found_reports.filter(
                Q(finder_name__icontains=query)
                | Q(phone__icontains=query)
                | Q(document_type__icontains=query)
                | Q(found_location__icontains=query)
                | Q(description__icontains=query)
            )
        context['found_reports'] = found_reports
        context['query'] = query
        return context
