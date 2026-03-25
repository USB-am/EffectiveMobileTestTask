from django.views.generic import ListView, DetailView
from .models import Guitar


class GuitarList(ListView):
    template_name = 'guitar/list.html'
    model = Guitar
    paginate_by = 50

    def get_context_data(self, **kwargs):
        kwargs.update({
            'title': 'EffectiveMobile TestTask',
        })
        return super().get_context_data(**kwargs)


class GuitarView(DetailView):
    template_name = 'guitar/detail.html'
    model = Guitar
