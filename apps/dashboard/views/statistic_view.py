from django.views.generic import FormView

from apps.dashboard.forms import StatisticFiltersForm
from apps.dashboard.services import statistic_service
from apps.user.mixins import AdminRequiredMixin


class StatisticView(AdminRequiredMixin, FormView):
    form_class = StatisticFiltersForm
    template_name = 'dashboard/statistic.html'

    def get_form_kwargs(self):
       kwargs = super().get_form_kwargs()
       kwargs['data'] = self.request.GET or None
       return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        form = context['form']

        start_date, end_date = None, None

        if form.is_bound and form.is_valid():
            start_date = form.cleaned_data['start_date']
            end_date = form.cleaned_data['end_date']

        statistic = statistic_service.get_statistic(
            start_date,
            end_date
        )
        context.update(statistic)

        return context

