from django.http import JsonResponse
from .models import Movimentacao

def listar_movimentacoes(request):
    movimentacoes = Movimentacao.objects.all().values(
        'id',
        'tipo',
        'quant_produto',
        'data_movimentacao',
        'usuario_id',
        'produto_id',
    )
    return JsonResponse(list(movimentacoes), safe=False)
