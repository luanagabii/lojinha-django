from django.db import migrations, models


VAULT_IMAGES = [
    'loja/img/skullector.webp',
    'loja/img/skullector-tywla.webp',
    'loja/img/dracu-vampheart.jpg',
]


def mark_vault_products(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    Produto.objects.using(schema_editor.connection.alias).filter(
        imagem__in=VAULT_IMAGES,
    ).update(somente_cofre=True)


def unmark_vault_products(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    Produto.objects.using(schema_editor.connection.alias).filter(
        imagem__in=VAULT_IMAGES,
    ).update(somente_cofre=False)


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0002_normalize_product_images'),
    ]

    operations = [
        migrations.AddField(
            model_name='produto',
            name='somente_cofre',
            field=models.BooleanField(
                default=False,
                verbose_name='Exibir somente no cofre',
            ),
        ),
        migrations.RunPython(mark_vault_products, unmark_vault_products),
    ]
