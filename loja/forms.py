from django import forms

from .models import AssinanteNewsletter, MensagemContato


class AssinanteNewsletterForm(forms.ModelForm):
    class Meta:
        model = AssinanteNewsletter
        fields = ('email',)
        widgets = {
            'email': forms.EmailInput(
                attrs={'placeholder': 'colecionador@email.com'}
            ),
        }

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()


class MensagemContatoForm(forms.ModelForm):
    class Meta:
        model = MensagemContato
        fields = ('nome', 'email', 'assunto', 'mensagem')
        widgets = {
            'nome': forms.TextInput(attrs={'placeholder': 'Seu nome'}),
            'email': forms.EmailInput(
                attrs={'placeholder': 'colecionador@email.com'}
            ),
            'assunto': forms.Select(),
            'mensagem': forms.Textarea(
                attrs={'rows': 5, 'placeholder': 'Escreva aqui...'}
            ),
        }
