from django.views.generic import TemplateView

class GuideDashboardView(TemplateView):
    template_name = 'guide/dashboard.html'


class GuideApplicantsView(TemplateView):
    template_name = 'guide/guide-applicants.html'


class GuideListView(TemplateView):
    template_name = 'guide/guide-list.html'


class GuideLocationView(TemplateView):
    template_name = 'guide/guide-location.html'


class SupportRequestReviewView(TemplateView):
    template_name = 'guide/support-request-review.html'


class GuideToursView(TemplateView):
    template_name = 'guide/guide-tours.html'


class ApplyForGuideView(TemplateView):
    template_name = 'guide/apply-for-guide.html'
