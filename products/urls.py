from django.urls import path
from .views import CarListView, CarDetailView

urlpatterns=[
    path('list/',CarListView.as_view()),
    path('detail/<int:pk>',CarDetailView.as_view())
]