import ntpath

from django.db import migrations


def normalize_product_images(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    database = schema_editor.connection.alias

    for produto in Produto.objects.using(database).only('pk', 'imagem').iterator():
        imagem = produto.imagem
        if ntpath.isabs(imagem) or imagem.startswith('/'):
            nome_arquivo = imagem.replace('\\', '/').rsplit('/', 1)[-1]
            Produto.objects.using(database).filter(pk=produto.pk).update(
                imagem=f'loja/img/{nome_arquivo}'
            )


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(normalize_product_images, migrations.RunPython.noop),
    ]
