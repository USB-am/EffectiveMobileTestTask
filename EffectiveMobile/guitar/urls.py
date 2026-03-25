from django.urls import path

from .views import GuitarList, GuitarView


urlpatterns = [
    path('', view=GuitarList.as_view(), name='guitars_list'),
    path('<int:guitar_id>/', view=GuitarView.as_view(), name='guitar'),
]
