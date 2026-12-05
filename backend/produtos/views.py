from django.http import JsonResponse
from .models import Produto

def listar_produtos(request):
    produtos = Produto.objects.all().values('id','nome', 'saldo', 'valor','data_cadastro')
    return JsonResponse(list(produtos), safe=False)