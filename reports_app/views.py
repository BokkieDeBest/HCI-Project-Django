from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DetailView, ListView

from .forms import ReportForm
from .models import Report


class ReportFeedView(ListView):
    model = Report
    template_name = "reports/report_list.html"
    context_object_name = "reports"
    paginate_by = 20


class ReportDetailView(DetailView):
    model = Report
    context_object_name = "report"


class ReportCreateView(LoginRequiredMixin, CreateView):
    model = Report
    form_class = ReportForm
    template_name = "reports/report_form.html"

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        messages.success(self.request, "Your report has been submitted.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("reports:confirm", kwargs={"ref": self.object.reference_number})


def report_confirm(request, ref):
    report = get_object_or_404(Report, reference_number=ref)
    if request.user.is_authenticated and report.reporter_id != request.user.id:
        messages.warning(request, "This confirmation is for another resident’s report.")
    return render(request, "reports/report_confirm.html", {"report": report})


@require_POST
def report_upvote(request, pk):
    get_object_or_404(Report, pk=pk)
    Report.objects.filter(pk=pk).update(upvotes=F("upvotes") + 1)
    next_url = request.POST.get("next")
    if next_url and next_url.startswith("/") and not next_url.startswith("//"):
        return redirect(next_url)
    return redirect("reports:detail", pk=pk)
