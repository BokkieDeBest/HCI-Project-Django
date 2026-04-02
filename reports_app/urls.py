from django.urls import path

from . import views

app_name = "reports"

urlpatterns = [
    path("", views.ReportFeedView.as_view(), name="feed"),
    path("submit/", views.ReportCreateView.as_view(), name="submit"),
    path("confirm/<str:ref>/", views.report_confirm, name="confirm"),
    path("<int:pk>/upvote/", views.report_upvote, name="upvote"),
    path("<int:pk>/", views.ReportDetailView.as_view(), name="detail"),
]
