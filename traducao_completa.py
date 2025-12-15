#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Tradução Completa para Português Brasileiro
Traduz todo o conteúdo mantendo estrutura
"""

import re

# Dicionário completo de traduções
TRANSLATIONS = {
    # Verbos de ação
    "Click": "Clique", "Select": "Selecione", "Enter": "Digite", "Create": "Criar",
    "Sign into": "Entre em", "Sign in to": "Entre em", "Sign in with": "Entre com",
    "Log in": "Entrar", "Log out": "Sair", "View": "Visualizar", "Browse": "Navegar",
    "Check": "Verificar", "Disable": "Desabilitar", "Enable": "Habilitar",
    "Share": "Compartilhar", "Add": "Adicionar", "Remove": "Remover",
    "Request": "Solicitar", "Follow": "Seguir", "See": "Ver", "Look for": "Procure por",
    
    # Termos técnicos
    "Database": "Banco de Dados", "Account": "Conta", "Password": "Senha",
    "Username": "Nome de usuário", "Workspace": "Espaço de Trabalho",
    "Schema": "Esquema", "Instance": "Instância", "Cloud": "Nuvem",
    "Administrator": "Administrador", "Admin": "Admin", "User": "Usuário",
    "Instructor": "Instrutor", "Learner": "Aluno", "Student": "Aluno",
    
    # Frases comuns
    "Note": "Nota", "Warning": "Aviso", "Important": "Importante",
    "If you": "Se você", "When": "Quando", "After": "Após", "Before": "Antes",
    "Once": "Uma vez que", "Then": "Então", "Also": "Também",
    "Using": "Usando", "With": "Com", "From": "De", "To": "Para",
}

# Traduções de frases completas
PHRASE_TRANSLATIONS = [
    # Títulos principais
    (r'Requesting Oracle Academy Cloud Program Oracle APEX accounts',
     'Solicitando Contas Oracle APEX do Oracle Academy Cloud Program'),
    (r'First Time Logging in to Oracle APEX',
     'Primeira Vez Entrando no Oracle APEX'),
    (r'Changing your Oracle APEX Cloud Password',
     'Alterando sua Senha do Oracle APEX Cloud'),
    (r'Unlocking/Locking your Oracle APEX Cloud Account',
     'Desbloqueando/Bloqueando sua Conta Oracle APEX Cloud'),
    (r'Viewing Learner Schemas on Cloud',
     'Visualizando Esquemas de Alunos na Nuvem'),
    (r'Browsing Learner Database Objects on Cloud',
     'Navegando Objetos de Banco de Dados de Alunos na Nuvem'),
    (r'Checking Homework Assignments from the Script Repository on Cloud',
     'Verificando Tarefas de Casa do Repositório de Scripts na Nuvem'),
    (r'Disable Auto-Commit',
     'Desabilitar Auto-Commit'),
    (r'Sharing your Autonomous Database Instance with Learners',
     'Compartilhando sua Instância de Autonomous Database com Alunos'),
    (r'How to add tables and data to APEX accounts',
     'Como adicionar tabelas e dados a contas APEX'),
    
    # Instruções passo a passo
    (r'Creating APEX Cloud Workspace:',
     'Criando Espaço de Trabalho APEX na Nuvem:'),
    (r'Sign into your Oracle Cloud Account\.',
     'Entre em sua Conta Oracle Cloud.'),
    (r'Click the Navigation Menu \(top left\), select Oracle Database and Autonomous Database\.',
     'Clique no Menu de Navegação (canto superior esquerdo), selecione Oracle Database e Autonomous Database.'),
    (r'Click <Your Database> from the list\.',
     'Clique em <Seu Banco de Dados> da lista.'),
    (r'If your database is stopped \(no activity for a period of 7 consecutive days\)',
     'Se seu banco de dados estiver parado (sem atividade por um período de 7 dias consecutivos)'),
    (r'see the Autonomous Database Startup guide',
     'consulte o guia de Inicialização do Autonomous Database'),
    (r'for instructions on restarting your Autonomous Database\.',
     'para instruções sobre como reiniciar seu Autonomous Database.'),
    (r'Click Database actions, View all database actions\.',
     'Clique em Database actions, Ver todas as ações do banco de dados.'),
    (r'Select APEX under the Development section\.',
     'Selecione APEX na seção Desenvolvimento.'),
    (r'Sign into Administration Services',
     'Entre nos Serviços de Administração'),
    (r'using the password supplied for administrator credentials',
     'usando a senha fornecida para credenciais de administrador'),
    (r'when creating your Autonomous Database instance',
     'ao criar sua instância do Autonomous Database'),
    (r'click Sign In to Administration\.',
     'clique em Entrar na Administração.'),
    (r'Given this is your first-time entering APEX, click Create Workspace\.',
     'Como esta é sua primeira vez entrando no APEX, clique em Criar Espaço de Trabalho.'),
    (r'Select New Schema\.',
     'Selecione Novo Esquema.'),
    (r'For Workspace Name enter an appropriate name\.',
     'Para o Nome do Espaço de Trabalho, digite um nome apropriado.'),
    (r'Enter a password to be used for APEX\.',
     'Digite uma senha para ser usada no APEX.'),
    (r'\(follow Oracle password guidelines shown here\)',
     '(siga as diretrizes de senha da Oracle mostradas aqui)'),
    (r'\(Note:  It is recommended this remain the same as your ADMIN password\)',
     '(Nota: É recomendado que esta seja a mesma que sua senha ADMIN)'),
    (r'Click Create Workspace\.',
     'Clique em Criar Espaço de Trabalho.'),
    (r'Click on the link within the success message\.',
     'Clique no link dentro da mensagem de sucesso.'),
    (r'If you miss the above link then to switch, click your admin account at the top right and select Log Out\.',
     'Se você perder o link acima, então para alternar, clique em sua conta de administrador no canto superior direito e selecione Sair.'),
    (r'Sign into your new Workspace using credentials established in step \d+\.',
     'Entre em seu novo Espaço de Trabalho usando as credenciais estabelecidas no passo anterior.'),
    (r'You will see your workspace at the top right\.  Begin using APEX!',
     'Você verá seu espaço de trabalho no canto superior direito. Comece a usar o APEX!'),
    
    # Outras frases comuns
    (r'This document describes',
     'Este documento descreve'),
    (r'administrative features',
     'recursos administrativos'),
    (r'instructions for',
     'instruções para'),
    (r'instructors \(with learners\)',
     'instrutores (com alunos)'),
    (r'to create tables and add data',
     'para criar tabelas e adicionar dados'),
    (r'provided by the Oracle Academy',
     'fornecidos pela Oracle Academy'),
    (r'If you and your learners are of the legal age',
     'Se você e seus alunos tiverem idade legal'),
    (r'of adulthood in your state or country',
     'de maioridade em seu estado ou país'),
    (r'would like to use APEX on an Autonomous Database',
     'gostariam de usar APEX em um Autonomous Database'),
    (r'you can request an Oracle Academy member cloud account',
     'você pode solicitar uma conta na nuvem de membro da Oracle Academy'),
    (r'For help on requesting your accounts',
     'Para obter ajuda sobre como solicitar suas contas'),
    (r'please see the Cloud and Software Platforms tile',
     'por favor, consulte o bloco Plataformas de Nuvem e Software'),
    (r'on the member hub home page',
     'na página inicial do hub de membros'),
    (r'and navigate to the Oracle Academy Cloud Program link',
     'e navegue até o link Oracle Academy Cloud Program'),
    (r'Quick Start APEX Cloud Guide for Instructors:',
     'Guia de Início Rápido APEX Cloud para Instrutores:'),
    (r'Request personal Cloud Account\.',
     'Solicite sua Conta Cloud pessoal.'),
    (r'Request student Cloud Accounts\.',
     'Solicite Contas Cloud de alunos.'),
    (r'Notify students that they will be receiving an email',
     'Notifique os alunos que eles receberão um e-mail'),
    (r'to set up their cloud accounts\.',
     'para configurar suas contas na nuvem.'),
    (r'Once students have setup Cloud accounts',
     'Após os alunos configurarem Contas Cloud'),
    (r'see Autonomous Database Startup Guide to',
     'consulte o Guia de Inicialização do Autonomous Database para'),
    (r'create Autonomous Database instance\.',
     'criar a instância do Autonomous Database.'),
    (r'Once Autonomous Database is created',
     'Após o Autonomous Database ser criado'),
    (r'see instructions in this guide to create APEX workspace\.',
     'consulte as instruções neste guia para criar o espaço de trabalho APEX.'),
    (r'Quick Start APEX Cloud Guide for Learners:',
     'Guia de Início Rápido APEX Cloud para Alunos:'),
    (r'It is recommended that students keep all passwords',
     'É recomendado que os alunos mantenham todas as senhas'),
    (r'associated with their Cloud, Autonomous DB, and APEX account the same\.',
     'associadas com suas contas Cloud, Autonomous DB e APEX as mesmas.'),
    (r'Look for Cloud account setup email',
     'Procure pelo e-mail de configuração da Conta Cloud'),
    (r'set up account',
     'configure a conta'),
    (r'document password\.',
     'documente a senha.'),
    (r'Follow instructor\'s instructions for setting up Autonomous Database\.',
     'Siga as instruções do instrutor para configurar o Autonomous Database.'),
    (r'Follow instructor\'s instructions for creating APEX workspace\.',
     'Siga as instruções do instrutor para criar o espaço de trabalho APEX.'),
    (r'Email your instructor the link to your APEX workspace\.',
     'Envie ao seu instrutor o link para seu espaço de trabalho APEX.'),
    (r'\(see APEX Learner Guide\)',
     '(consulte o Guia do Aluno APEX)'),
    
    # Mais traduções
    (r'Click on Manage Workspaces',
     'Clique em Gerenciar Espaços de Trabalho'),
    (r'and then Manage Developers and Users',
     'e então Gerenciar Desenvolvedores e Usuários'),
    (r'Select a user and the Create/Edit User page appears',
     'Selecione um usuário e a página Criar/Editar Usuário aparece'),
    (r'then scroll down to Account Privileges\.',
     'então role para baixo até Privilégios da Conta.'),
    (r'Using the Account Availability dropdown',
     'Usando o menu suspenso Disponibilidade da Conta'),
    (r'select the Unlocked option to make the account available',
     'selecione a opção Desbloqueado para tornar a conta disponível'),
    (r'or Locked to make the account unavailable\.',
     'ou Bloqueado para tornar a conta indisponível.'),
    
    # Mais traduções comuns
    (r'Click on Manage Workspaces and then Manage Developers and Users',
     'Clique em Gerenciar Espaços de Trabalho e então Gerenciar Desenvolvedores e Usuários'),
    (r'Select a user and the Create/Edit User page appears',
     'Selecione um usuário e a página Criar/Editar Usuário aparece'),
    (r'then scroll down to Account Privileges\.',
     'então role para baixo até Privilégios da Conta.'),
    (r'select the Unlocked option',
     'selecione a opção Desbloqueado'),
    (r'to make the account available',
     'para tornar a conta disponível'),
    (r'or Locked to make the account unavailable',
     'ou Bloqueado para tornar a conta indisponível'),
    (r'names may be trademarks of their respective owners',
     'nomes podem ser marcas registradas de seus respectivos proprietários'),
    (r'Select the',
     'Selecione o'),
    (r'option to',
     'opção para'),
    (r'make the',
     'tornar o'),
    (r'available',
     'disponível'),
    (r'unavailable',
     'indisponível'),
]

def translate_complete_text(text):
    """Traduz texto completo mantendo estrutura"""
    if not text or not text.strip():
        return text
    
    # Remove copyright
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    text = re.sub(r'Copyright ©.*?\n', '', text, flags=re.MULTILINE)
    
    # Remove números de página isolados
    text = re.sub(r'^\d+\s*$', '', text, flags=re.MULTILINE)
    
    # Aplica traduções de frases (mais específicas primeiro)
    for pattern, replacement in PHRASE_TRANSLATIONS:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.MULTILINE)
    
    # Traduz palavras individuais (ordena por tamanho para evitar substituições parciais)
    sorted_translations = sorted(TRANSLATIONS.items(), key=lambda x: len(x[0]), reverse=True)
    for en, pt in sorted_translations:
        # Não traduz se for parte de um termo técnico já traduzido
        if any(term in en for term in ['Oracle', 'APEX', 'Autonomous', 'Database']):
            continue
        pattern = r'\b' + re.escape(en) + r'\b'
        text = re.sub(pattern, pt, text, flags=re.IGNORECASE)
    
    # Traduções finais de palavras soltas
    final_replacements = [
        (r'\bPara\b', 'para'),  # Corrige "Para" que foi traduzido de "To"
        (r'\bConta\b', 'conta'),  # Corrige "Conta" capitalizado
        (r'\bBanco de Dados\b', 'Banco de Dados'),  # Mantém termo técnico
        (r'\bthe\b', ''),  # Remove "the" restante
        (r'\ba\b', ''),  # Remove "a" restante
        (r'\ban\b', ''),  # Remove "an" restante
    ]
    
    for pattern, replacement in final_replacements:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    
    # Limpa espaços extras
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' +', ' ', text)
    text = re.sub(r'\s+([,\.;:])', r'\1', text)  # Remove espaços antes de pontuação
    
    return text.strip()

if __name__ == "__main__":
    # Teste
    test = "Click the Navigation Menu (top left), select Oracle Database and Autonomous Database."
    print("Original:", test)
    print("Traduzido:", translate_complete_text(test))

