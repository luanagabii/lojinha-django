from django.db import migrations


CATALOG_DETAILS = {
    'loja/img/operetta-basica.avif': ('G1', 'Muito bom'),
    'loja/img/rochelle-freakduchic.jpg': ('G1', 'Excelente'),
    'loja/img/cupido-g3.jpg': ('G3', 'Perfeita'),
    'loja/img/cleo-ofthedance.webp': ('G1', 'Lacrada na caixa'),
}


def populate_catalog_details(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    products = Produto.objects.using(schema_editor.connection.alias)
    for image, (generation, condition) in CATALOG_DETAILS.items():
        products.filter(imagem=image).update(
            geracao=generation,
            estado=condition,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0004_produto_estado_produto_geracao'),
    ]

    operations = [
        migrations.RunPython(populate_catalog_details, migrations.RunPython.noop),
    ]
