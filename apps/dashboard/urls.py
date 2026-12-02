from django.urls import path

from apps.dashboard.views.dashboard_view import DashboardView
from apps.dashboard.views.statistic_view import StatisticView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('statistic/', StatisticView.as_view(), name='admin_statistic')
]
