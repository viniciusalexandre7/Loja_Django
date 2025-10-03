from django.db import models
from django.core.validators import MinValueValidator

class Categoria(models.Model):
    nome = models.CharField(max_length=255)

    def __str__(self):
        return self.nome

class Cor(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField(max_length=1000)
    preco = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0.01)])
    estoque = models.IntegerField(validators=[MinValueValidator(0)])
    imagem = models.ImageField(upload_to='produtos/', blank=True, null=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    cores = models.ManyToManyField(Cor, blank=True)
    
    def __str__(self):
        return self.nome
