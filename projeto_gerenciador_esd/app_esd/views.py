from django.shortcuts import render, redirect, get_object_or_404
from .models import Funcionario, Equipamento
from .tasks import enviar_notificacao_webhook
from django.contrib import messages
from .forms import EquipamentoForm


def home(request):
    return render(request, 'funcionarios/home.html')
def criar_funcionario(request):
    if request.method == 'POST':
        # Get data from form
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        # Create a new Funcionario instance
        novo_funcionario = Funcionario(nome=nome, email=email)
        novo_funcionario.set_password(senha) # Hash the password
        novo_funcionario.save()

        # Redirect to a new page, e.g., a list of users
        return redirect('listagem_funcionarios')

    # If it's a GET request, just show the form (same as home view)
    return render(request, 'funcionarios/home.html')

def listar_funcionarios(request):
    funcionarios = {'funcionarios': Funcionario.objects.all()}
    return render(request, 'funcionarios/listagem.html', funcionarios)

def deletar_funcionario(request, funcionario_id):
    # Busca o funcionário pelo ID ou retorna um erro 404 se não encontrar
    funcionario = get_object_or_404(Funcionario, id=funcionario_id)
    funcionario.delete()
    return redirect('listagem_funcionarios')

# --- Equipamento CRUD Views ---

def listar_equipamentos(request):
    equipamentos = Equipamento.objects.all()
    # ATENÇÃO: Chamar update_status() aqui é uma má prática.
    # Uma requisição GET não deve alterar dados no banco.
    # Isso causa N+1 escritas no banco a cada listagem.
    # A atualização de status deve ser feita por uma tarefa agendada (Celery Beat/Cron).
    for eq in equipamentos:
        eq.update_status()
    return render(request, 'equipamentos/listar_equipamentos.html', {'equipamentos': equipamentos})

def criar_equipamento(request):
    if request.method == 'POST':
        form = EquipamentoForm(request.POST)
        if form.is_valid():
            equipamento = form.save()
            equipamento.update_status() # Define o status inicial
            enviar_notificacao_webhook.delay(equipamento.id)
            messages.success(request, 'Equipamento cadastrado com sucesso!')
            return redirect('listar_equipamentos')
        else:
            # Se o formulário for inválido, ele será re-renderizado com os erros.
            messages.error(request, 'Corrija os erros abaixo.')
    else:
        form = EquipamentoForm()
    return render(request, 'equipamentos/form_equipamento.html', {'form': form})   

def editar_equipamento(request, equipamento_id):
    equipamento = get_object_or_404(Equipamento, id=equipamento_id)
    
    if request.method == 'POST':
        form = EquipamentoForm(request.POST, instance=equipamento)
        if form.is_valid():
            equipamento = form.save()
            equipamento.update_status() # Reavalia o status
            enviar_notificacao_webhook.delay(equipamento.id)
            messages.success(request, 'Equipamento atualizado com sucesso!')
            return redirect('listar_equipamentos')
        else:
            messages.error(request, 'Corrija os erros abaixo.')
    else:
        form = EquipamentoForm(instance=equipamento)
    return render(request, 'equipamentos/form_equipamento.html', {'form': form, 'equipamento': equipamento})
def deletar_equipamento(request, equipamento_id):
    equipamento = get_object_or_404(Equipamento, id=equipamento_id)
    equipamento.delete()
    return redirect('listar_equipamentos')