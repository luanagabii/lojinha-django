def carrinho_quantidade(request):
    carrinho = request.session.get('carrinho', {})
    quantidade = len(carrinho) if isinstance(carrinho, dict) else 0
    return {'carrinho_quantidade': quantidade}
