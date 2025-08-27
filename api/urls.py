from django.urls import path
from .views import (
    GenerateView,
    ClearContextView,
    ListModelsView,
    RegisterView,
    GetStatusView
)

urlpatterns = [
    # Основные эндпоинты API
    path('generate/', GenerateView.as_view(), name='generate'),
    path('clear-context/', ClearContextView.as_view(), name='clear-context'),
    path('list-models/', ListModelsView.as_view(), name='list-models'),
    path('register/', RegisterView.as_view(), name='register'),
    path('status/', GetStatusView.as_view(), name='status'),
    
    # Дополнительные эндпоинты при необходимости
    # path('history/', MessageHistoryView.as_view(), name='history'),
]