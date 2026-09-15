from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from accounts.views import RegisterView, login_view
from documents.views import FeedbackCreateView, FoundDocumentCreateView, LostDocumentCreateView, SearchDocumentListView
from matching.views import AdminDashboardView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-dashboard/', AdminDashboardView.as_view(), name='admin-dashboard'),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('login/', login_view, name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('report-lost/', LostDocumentCreateView.as_view(), name='report-lost'),
    path('report-found/', FoundDocumentCreateView.as_view(), name='report-found'),
    path('help-center/', FeedbackCreateView.as_view(), name='help-center'),
    path('search/', SearchDocumentListView.as_view(), name='search'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
