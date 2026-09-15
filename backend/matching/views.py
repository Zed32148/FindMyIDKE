from django.views.generic import TemplateView

from documents.models import FoundDocumentReport, LostDocumentReport
from matching.services import get_matching_results


class MatchingDashboardView(TemplateView):
    template_name = 'search.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['lost_reports'] = LostDocumentReport.objects.all().order_by('-created_at')
        context['found_reports'] = FoundDocumentReport.objects.all().order_by('-created_at')
        context['match_results'] = get_matching_results()
        return context


class AdminDashboardView(TemplateView):
    template_name = 'admin_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['lost_reports'] = LostDocumentReport.objects.count()
        context['found_reports'] = FoundDocumentReport.objects.count()
        context['match_results'] = get_matching_results()[:10]
        return context
