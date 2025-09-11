from django.contrib import admin
from .models import Funcionario, Equipamento, EquipamentoFuncionario

class EquipamentoFuncionarioInline(admin.TabularInline):
    model = EquipamentoFuncionario
    extra = 1
    verbose_name = "Equipamento Associado"
    verbose_name_plural = "Equipamentos Associados"

class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email')
    search_fields = ('nome', 'email')
    inlines = (EquipamentoFuncionarioInline,)

class EquipamentoAdmin(admin.ModelAdmin):
    list_display = ('nome_equipamento', 'numero_serie', 'data_validade', 'status_validade')
    search_fields = ('nome_equipamento', 'numero_serie')
    list_filter = ('status_validade', 'data_validade')
    inlines = (EquipamentoFuncionarioInline,)

admin.site.register(Funcionario, FuncionarioAdmin)
admin.site.register(Equipamento, EquipamentoAdmin)
admin.site.register(EquipamentoFuncionario)
