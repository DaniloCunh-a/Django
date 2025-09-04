from django.shortcuts import render, redirect, get_object_or_404
from .models import Funcionario, Equipamento
from datetime import datetime
from .tasks import enviar_notificacao_webhook
from django.contrib import messages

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
    # Atualiza o status de todos os equipamentos ao listar para garantir que a validade esteja correta
    for eq in equipamentos:
        eq.update_status()
    return render(request, 'equipamentos/listar_equipamentos.html', {'equipamentos': equipamentos})

def criar_equipamento(request):
    if request.method == 'POST':
        numero_serie = request.POST.get('numero_serie')
        # Validação: Verifica se o número de série já existe
        if Equipamento.objects.filter(numero_serie=numero_serie).exists():
            messages.error(request, 'Erro: Este número de série já está cadastrado.')
            # Retorna para o formulário, mantendo os dados que o usuário digitou
            return render(request, 'equipamentos/form_equipamento.html', {'form_data': request.POST})
        
        data_validade_str = request.POST.get('data_validade')
        # Converte a string da data (formato YYYY-MM-DD) para um objeto date
        data_validade_obj = datetime.strptime(data_validade_str, '%Y-%m-%d').date()

        equipamento = Equipamento(
            nome_equipamento=request.POST.get('nome_equipamento'),
            numero_serie=numero_serie,
            data_validade=data_validade_obj
        )
        equipamento.save()
        equipamento.update_status() # Define o status inicial (Válido ou Expirado)
        # Dispara a tarefa do webhook em segundo plano
        enviar_notificacao_webhook.delay(equipamento.id)
        return redirect('listar_equipamentos')
    
    return render(request, 'equipamentos/form_equipamento.html')

def editar_equipamento(request, equipamento_id):
    equipamento = get_object_or_404(Equipamento, id=equipamento_id)
    
    if request.method == 'POST':
        numero_serie = request.POST.get('numero_serie')
         # Validação: Verifica se outro equipamento já usa este número de série
        if Equipamento.objects.filter(numero_serie=numero_serie).exclude(pk=equipamento_id).exists():
            messages.error(request, 'Erro: Este número de série já pertence a outro equipamento.')
            # Retorna para o formulário de edição com os dados originais do equipamento e a mensagem de erro
            return render(request, 'equipamentos/form_equipamento.html', {'equipamento': equipamento})

        data_validade_str = request.POST.get('data_validade')
        # Converte a string da data (formato YYYY-MM-DD) para um objeto date
        data_validade_obj = datetime.strptime(data_validade_str, '%Y-%m-%d').date()

        equipamento.nome_equipamento = request.POST.get('nome_equipamento')
        equipamento.numero_serie = numero_serie
        equipamento.data_validade = data_validade_obj
        equipamento.save()
        equipamento.update_status() # Re-avalia o status após a edição
        # Dispara a tarefa do webhook em segundo plano
        enviar_notificacao_webhook.delay(equipamento.id)
        return redirect('listar_equipamentos')

    return render(request, 'equipamentos/form_equipamento.html', {'equipamento': equipamento})

def deletar_equipamento(request, equipamento_id):
    equipamento = get_object_or_404(Equipamento, id=equipamento_id)
    equipamento.delete()
    return redirect('listar_equipamentos')