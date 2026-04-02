from django.contrib.auth import get_user_model
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView

from reports_app.models import Report

User = get_user_model()


def landing(request):
    return render(request, "community/landing.html")


class RegisterView(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = "community/register.html"
    success_url = reverse_lazy("dashboard")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "community/dashboard.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        qs = Report.objects.filter(reporter=self.request.user)
        ctx["reports"] = qs
        ctx["total"] = qs.count()
        ctx["logged"] = qs.filter(status=Report.Status.LOGGED).count()
        ctx["in_progress"] = qs.filter(status=Report.Status.IN_PROGRESS).count()
        ctx["resolved"] = qs.filter(status=Report.Status.RESOLVED).count()
        return ctx
