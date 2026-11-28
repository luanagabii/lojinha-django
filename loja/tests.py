from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse

from .models import AssinanteNewsletter, MensagemContato, Produto


class ProductPageTests(TestCase):
    def setUp(self):
        self.produto = Produto.objects.create(
            nome='Operetta',
            subtitulo='Básica (Wave 1) · 2011',
            linha='Básica (Wave 1)',
            ano=2011,
            descricao='Descrição do produto de teste.',
            preco='25.50',
            imagem='loja/img/produto-teste.jpg',
            geracao='G1',
            estado='Perfeita, muito bem cuidada.',
            cabelo='Feito novamente.',
            acessorios='Completa.',
            caixa='Não acompanha.',
            marcas='Nenhum desgaste.',
        )
        self.produtos_cofre = [
            Produto.objects.create(
                nome=nome,
                descricao='Edição exclusiva do cofre.',
                preco=preco,
                imagem=imagem,
                somente_cofre=True,
            )
            for nome, preco, imagem in (
                ('Scarah Screams - Skullector', '1890.00', 'loja/img/skullector.webp'),
                ('Twyla - Sweet Screams Sdcc', '2590.00', 'loja/img/skullector-tywla.webp'),
                ('Draculaura - Vampire Heart', '1890.00', 'loja/img/dracu-vampheart.jpg'),
            )
        ]

    def test_home_lists_products_from_database(self):
        response = self.client.get(reverse('loja:index'))

        self.assertContains(response, self.produto.nome)
        self.assertContains(response, self.produto.subtitulo)
        self.assertContains(response, 'src="/static/loja/img/produto-teste.jpg"')
        self.assertContains(response, 'id="f-g1"')
        self.assertContains(response, 'id="f-g2"')
        self.assertContains(response, 'id="f-g3"')
        self.assertContains(response, 'class="geracao">G1</span>')
        self.assertContains(response, 'class="estado">Perfeita, muito bem cuidada.</span>')
        self.assertEqual(list(response.context['produtos']), [self.produto])
        for produto in self.produtos_cofre:
            self.assertContains(response, produto.nome.split(' - ')[0])
            self.assertContains(
                response,
                f'href="{reverse("loja:produto", args=[produto.pk])}"',
            )
        self.assertContains(
            response,
            f'href="{reverse("loja:produto", args=[self.produtos_cofre[2].pk])}" aria-label="Ver produto Draculaura"',
        )
        self.assertContains(
            response,
            f'href="{reverse("loja:produto", args=[self.produtos_cofre[0].pk])}" aria-label="Ver produto Scarah Screams"',
        )
        self.assertContains(
            response,
            f'href="{reverse("loja:produto", args=[self.produtos_cofre[1].pk])}" aria-label="Ver produto Twyla"',
        )
        self.assertContains(
            response,
            reverse('loja:produto', args=[self.produto.pk]),
        )

    def test_product_page_shows_selected_product(self):
        response = self.client.get(
            reverse('loja:produto', args=[self.produto.pk])
        )

        self.assertContains(response, self.produto.nome)
        self.assertContains(response, self.produto.subtitulo)
        self.assertContains(response, self.produto.descricao)
        self.assertContains(response, 'R$ 25,50')
        self.assertContains(response, 'Ficha técnica')
        self.assertContains(response, 'Voltar à loja')
        for value in (
            'Linha',
            'Básica (Wave 1)',
            'Ano',
            '2011',
            'Geração',
            'G1',
            'Perfeita, muito bem cuidada.',
            'Feito novamente.',
            'Completa.',
            'Não acompanha.',
            'Nenhum desgaste.',
        ):
            self.assertContains(response, value)

    def test_product_pages_show_their_individual_technical_details(self):
        products = (
            {
                'nome': 'Rochelle Goyle',
                'imagem': 'loja/img/rochelle-freakduchic.jpg',
                'linha': 'Freak Du Chic',
                'ano': 2015,
                'geracao': 'G1',
                'estado': 'Ótimo estado.',
                'cabelo': 'Bagunçado.',
                'acessorios': 'Incompleta.',
                'caixa': 'Não acompanha.',
                'marcas': 'Nenhum desgaste.',
            },
            {
                'nome': 'Cupido Asteria',
                'imagem': 'loja/img/cupido-g3.jpg',
                'linha': 'Scary Sweet Birthday',
                'ano': 2025,
                'geracao': 'G3',
                'estado': 'Perfeita, muito bem cuidada.',
                'cabelo': 'Cabelo solto, alterado.',
                'acessorios': 'Completa.',
                'caixa': 'Não acompanha.',
                'marcas': 'Nenhum desgaste.',
            },
            {
                'nome': 'Cleo De Nile',
                'imagem': 'loja/img/cleo-ofthedance.webp',
                'linha': 'Dawn of the Dance - Creeproduction',
                'ano': 2026,
                'geracao': 'G1',
                'estado': 'Lacrada',
                'acessorios': 'Completa.',
                'caixa': 'Acompanha.',
                'marcas': 'Sem desgaste.',
            },
            {
                'nome': 'Scarah Screams',
                'imagem': 'loja/img/skullector.webp',
                'linha': 'Skullector',
                'ano': 2026,
                'estado': 'Lacrada',
                'acessorios': 'Completa.',
                'caixa': 'Acompanha.',
                'marcas': 'Sem desgaste.',
            },
            {
                'nome': 'Twyla',
                'imagem': 'loja/img/skullector-tywla.webp',
                'linha': 'Skullector',
                'ano': 2026,
                'estado': 'Lacrada',
                'acessorios': 'Completa.',
                'caixa': 'Acompanha.',
                'marcas': 'Sem desgaste.',
            },
            {
                'nome': 'Draculaura',
                'imagem': 'loja/img/dracu-vampheart.jpg',
                'linha': 'Collector Edition',
                'ano': 2023,
                'geracao': 'G1',
                'estado': 'Perfeita',
                'cabelo': 'De fábrica.',
                'acessorios': 'Completa.',
                'caixa': 'Acompanha.',
                'marcas': 'Sem desgaste.',
            },
        )

        for details in products:
            with self.subTest(product=details['nome']):
                product = Produto.objects.create(
                    descricao='Produto de teste.',
                    preco='25.50',
                    **details,
                )
                response = self.client.get(
                    reverse('loja:produto', args=[product.pk])
                )

                for value in details.values():
                    self.assertContains(response, str(value))
                for label in ('Linha', 'Ano', 'Estado', 'Acessórios', 'Caixa', 'Marcas'):
                    self.assertContains(response, label)

    def test_product_image_links_to_its_product_page(self):
        response = self.client.get(reverse('loja:index'))

        self.assertContains(
            response,
            f'href="{reverse("loja:produto", args=[self.produto.pk])}" aria-label="Ver {self.produto.nome}"',
        )

    def test_cart_adds_unique_product_only_once_and_shows_its_image(self):
        add_url = reverse('loja:adicionar', args=[self.produto.pk])
        self.client.post(add_url)
        self.client.post(add_url)

        response = self.client.get(reverse('loja:carrinho'))

        self.assertContains(
            response,
            f'src="/static/{self.produto.imagem}" alt="{self.produto.nome}"',
        )
        self.assertContains(response, 'Quantidade: 1')
        self.assertEqual(response.context['total'], Decimal(self.produto.preco))
        self.assertEqual(
            self.client.session['carrinho'][str(self.produto.pk)],
            1,
        )
        self.assertContains(response, 'class="checkout-form"')

    def test_menu_shows_unique_cart_item_count(self):
        session = self.client.session
        session['carrinho'] = {
            str(self.produto.pk): 1,
            str(self.produtos_cofre[0].pk): 1,
        }
        session.save()

        for url in (
            reverse('loja:index'),
            reverse('loja:produto', args=[self.produto.pk]),
            reverse('loja:carrinho'),
            reverse('loja:cofre'),
            reverse('loja:contato'),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertContains(
                    response,
                    '<span class="contador-carrinho">2</span>',
                )

    def test_empty_cart_menu_shows_zero(self):
        response = self.client.get(reverse('loja:index'))

        self.assertContains(
            response,
            '<span class="contador-carrinho">0</span>',
        )

    def test_cart_normalizes_existing_duplicate_quantities(self):
        session = self.client.session
        session['carrinho'] = {str(self.produto.pk): 3}
        session.save()

        response = self.client.get(reverse('loja:carrinho'))

        self.assertEqual(response.context['itens'][0]['quantidade'], 1)
        self.assertEqual(response.context['total'], Decimal(self.produto.preco))
        self.assertEqual(
            self.client.session['carrinho'][str(self.produto.pk)],
            1,
        )

    def test_cart_empty_state_keeps_products_link_separate(self):
        response = self.client.get(reverse('loja:carrinho'))

        self.assertContains(response, 'class="carrinho-vazio"')
        self.assertContains(response, 'Seu carrinho está vazio.')
        self.assertContains(response, 'Ver produtos')

    def test_add_product_requires_post(self):
        response = self.client.get(
            reverse('loja:adicionar', args=[self.produto.pk])
        )

        self.assertEqual(response.status_code, 405)

    def test_unknown_product_returns_404(self):
        response = self.client.get(reverse('loja:produto', args=[9999]))

        self.assertEqual(response.status_code, 404)

    def test_cofre_page_is_available_from_homepage(self):
        response = self.client.get(reverse('loja:cofre'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'The <em>Vault</em>')
        for produto in self.produtos_cofre:
            self.assertContains(response, produto.nome)
        self.assertNotContains(response, self.produto.nome)

    def test_contact_page_is_linked_from_homepage(self):
        response = self.client.get(reverse('loja:index'))

        self.assertContains(
            response,
            f'href="{reverse("loja:contato")}"',
        )

        contact_response = self.client.get(reverse('loja:contato'))
        self.assertEqual(contact_response.status_code, 200)
        self.assertContains(contact_response, 'Fale com a galeria')
        self.assertContains(contact_response, 'Enviar mensagem')

    def test_contact_form_saves_message_and_shows_confirmation(self):
        response = self.client.post(
            reverse('loja:contato'),
            {
                'nome': 'Colecionadora',
                'email': 'colecionadora@example.com',
                'assunto': 'Dúvida sobre uma peça',
                'mensagem': 'Gostaria de saber mais sobre a Operetta.',
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(MensagemContato.objects.count(), 1)
        mensagem = MensagemContato.objects.get()
        self.assertEqual(mensagem.nome, 'Colecionadora')
        self.assertEqual(mensagem.email, 'colecionadora@example.com')
        self.assertEqual(mensagem.assunto, 'Dúvida sobre uma peça')
        self.assertEqual(
            mensagem.mensagem,
            'Gostaria de saber mais sobre a Operetta.',
        )
        self.assertContains(response, 'Sua mensagem foi enviada.')

    def test_contact_form_rejects_invalid_email_and_unknown_subject(self):
        response = self.client.post(
            reverse('loja:contato'),
            {
                'nome': 'Colecionadora',
                'email': 'email-invalido',
                'assunto': 'Assunto não permitido',
                'mensagem': 'Mensagem de teste.',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertEqual(MensagemContato.objects.count(), 0)

    def test_newsletter_form_saves_email_and_shows_confirmation(self):
        response = self.client.get(reverse('loja:index'))

        self.assertContains(
            response,
            f'action="{reverse("loja:obrigadoemail")}"',
        )

        response = self.client.post(
            reverse('loja:obrigadoemail'),
            {'email': '  Collector@example.com  '},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'loja/obrigadoemail.html')
        self.assertContains(response, 'Convite recebido!')
        self.assertTrue(
            AssinanteNewsletter.objects.filter(
                email='collector@example.com',
            ).exists()
        )

    def test_newsletter_form_rejects_invalid_email_without_saving(self):
        response = self.client.post(
            reverse('loja:obrigadoemail'),
            {'email': 'email-invalido'},
            follow=True,
        )

        self.assertRedirects(response, f"{reverse('loja:index')}#contato")
        self.assertEqual(AssinanteNewsletter.objects.count(), 0)
        self.assertContains(response, 'endereço de e-mail válido')

    def test_newsletter_form_is_post_only_and_duplicate_is_idempotent(self):
        url = reverse('loja:obrigadoemail')
        self.assertEqual(self.client.get(url).status_code, 405)

        self.client.post(url, {'email': 'collector@example.com'})
        self.client.post(url, {'email': 'collector@example.com'})
        self.assertEqual(AssinanteNewsletter.objects.count(), 1)

    def test_all_html_pages_load_static_on_first_line(self):
        templates = Path(settings.BASE_DIR, 'loja', 'templates', 'loja')

        for template in templates.glob('*.html'):
            with self.subTest(template=template.name):
                self.assertEqual(
                    template.read_text(encoding='utf-8').splitlines()[0],
                    '{% load static %}',
                )
