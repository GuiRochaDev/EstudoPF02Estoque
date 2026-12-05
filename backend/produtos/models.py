from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    saldo = models.IntegerField(default=0)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} (Saldo: {self.saldo})"


