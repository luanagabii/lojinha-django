from django.db import models

# Create your models here.
# Cada classe deste arquivo vira uma tabela no banco de dados.
from django.db import models # ferramentas para criar models

class Produto(models.Model): # cria a tabela &quot;Produto&quot;
    nome = models.CharField(max_length=100) # texto curto de até 100 caracteres
    subtitulo = models.CharField(max_length=120, blank=True)
    linha = models.CharField(max_length=120, blank=True)
    ano = models.PositiveSmallIntegerField(null=True, blank=True)
    descricao = models.TextField() # texto longo
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    # número com 2 casas decimais (ex.: 4.50)
    # caminho da imagem dentro da pasta static; help_text é a
    # dica mostrada no admin
    imagem = models.CharField(max_length=200, help_text="Ex.:loja/img/produto1.jpg")
    somente_cofre = models.BooleanField(
        default=False,
        verbose_name="Exibir somente no cofre",
    )
    geracao = models.CharField(
        max_length=2,
        choices=(('G1', 'G1'), ('G2', 'G2'), ('G3', 'G3')),
        blank=True,
    )
    estado = models.CharField(max_length=50, blank=True)
    cabelo = models.CharField(max_length=100, blank=True)
    acessorios = models.CharField(max_length=100, blank=True)
    caixa = models.CharField(max_length=50, blank=True)
    marcas = models.CharField(max_length=100, blank=True)

    def __str__(self): # define como o produto aparece escrito (no admin, por exemplo)
        return self.nome # mostra o nome do produto


class MensagemContato(models.Model):
    ASSUNTOS = (
        ('Dúvida sobre uma peça', 'Dúvida sobre uma peça'),
        ('Pedido e envio', 'Pedido e envio'),
        ('Venda de uma boneca para o acervo', 'Venda de uma boneca para o acervo'),
        ('Outro assunto', 'Outro assunto'),
    )

    nome = models.CharField(max_length=100, verbose_name='Nome')
    email = models.EmailField(verbose_name='E-mail')
    assunto = models.CharField(max_length=100, choices=ASSUNTOS)
    mensagem = models.TextField()
    criada_em = models.DateTimeField(auto_now_add=True, verbose_name='Recebida em')

    class Meta:
        ordering = ('-criada_em',)
        verbose_name = 'mensagem de contato'
        verbose_name_plural = 'mensagens de contato'

    def __str__(self):
        return f'{self.assunto} — {self.nome}'


class AssinanteNewsletter(models.Model):
    email = models.EmailField(unique=True, verbose_name='E-mail')
    criada_em = models.DateTimeField(auto_now_add=True, verbose_name='Cadastrado em')

    class Meta:
        ordering = ('-criada_em',)
        verbose_name = 'assinante da newsletter'
        verbose_name_plural = 'assinantes da newsletter'

    def __str__(self):
        return self.email