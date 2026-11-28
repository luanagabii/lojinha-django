from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import AssinanteNewsletterForm, MensagemContatoForm
from .models import AssinanteNewsletter, Produto


def index(request):
    produtos = Produto.objects.filter(somente_cofre=False)
    produtos_destaque = {
        produto.imagem: produto
        for produto in Produto.objects.filter(
            imagem__in=(
                'loja/img/dracu-vampheart.jpg',
                'loja/img/skullector.webp',
                'loja/img/skullector-tywla.webp',
            )
        )
    }
    return render(request, 'loja/index.html', {
        'produtos': produtos,
        'draculaura': produtos_destaque.get('loja/img/dracu-vampheart.jpg'),
        'scarah': produtos_destaque.get('loja/img/skullector.webp'),
        'twyla': produtos_destaque.get('loja/img/skullector-tywla.webp'),
    })


def produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    carrinho = request.session.get('carrinho', {})
    return render(request, 'loja/produto.html', {
        'produto': produto,
        'no_carrinho': str(produto.id) in carrinho,
    })


@require_POST
def adicionar(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    carrinho = request.session.get('carrinho', {})
    carrinho.setdefault(str(produto.id), 1)
    request.session['carrinho'] = carrinho
    return redirect('loja:carrinho')


@require_POST
def remover(request, produto_id):
    carrinho = request.session.get('carrinho', {})
    carrinho.pop(str(produto_id), None)
    request.session['carrinho'] = carrinho
    return redirect('loja:carrinho')


def carrinho(request):
    dados = request.session.get('carrinho', {})
    itens = []
    total = 0

    for produto_id in dados:
        quantidade = 1
        if dados[produto_id] != quantidade:
            dados[produto_id] = quantidade
        produto = get_object_or_404(Produto, id=produto_id)
        subtotal = produto.preco * quantidade
        total += subtotal
        itens.append({
            'produto': produto,
            'quantidade': quantidade,
            'subtotal': subtotal,
        })

    request.session['carrinho'] = dados
    return render(request, 'loja/carrinho.html', {
        'itens': itens,
        'total': total,
    })


def finalizar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome', '').strip()
        whatsapp = request.POST.get('whatsapp', '').strip()
        if not nome or not whatsapp or not request.session.get('carrinho'):
            return redirect('loja:carrinho')

        request.session['carrinho'] = {}
        return render(request, 'loja/obrigado.html', {
            'nome': nome,
            'whatsapp': whatsapp,
        })
    return redirect('loja:carrinho')


def obrigado(request):
    return render(request, 'loja/obrigado.html')


@require_POST
def obrigadoemail(request):
    form = AssinanteNewsletterForm(request.POST)
    if not form.is_valid():
        messages.error(
            request,
            'Informe um endereço de e-mail válido para se cadastrar.',
        )
        return redirect(f"{reverse('loja:index')}#contato")

    AssinanteNewsletter.objects.get_or_create(
        email=form.cleaned_data['email'],
    )
    return render(request, 'loja/obrigadoemail.html')


def cofre(request):
    produtos = Produto.objects.filter(somente_cofre=True)
    return render(request, 'loja/cofre.html', {'produtos': produtos})


def contato(request):
    if request.method == 'POST':
        form = MensagemContatoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Sua mensagem foi enviada. Obrigada por entrar em contato!',
            )
            return redirect('loja:contato')
    else:
        form = MensagemContatoForm()

    return render(request, 'loja/contato.html', {'form': form})