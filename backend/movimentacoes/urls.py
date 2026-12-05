from django.urls import path
from .views import listar_movimentacoes

urlpatterns = [
    path('movimentacoes/', listar_movimentacoes),
]