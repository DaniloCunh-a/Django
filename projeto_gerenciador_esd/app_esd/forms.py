from django import forms
from .models import Equipamento

class EquipamentoForm(forms.ModelForm):
    class Meta:
        model = Equipamento
        fields = ['nome_equipamento', 'numero_serie', 'data_validade']
        widgets = {
            'data_validade': forms.DateInput(attrs={'type': 'date'}),
        }

