#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Completo de Material HTML em Português Brasileiro
Com menu lateral navegável e organização por módulos
"""

import os
import re
import shutil
from pathlib import Path
from datetime import datetime

# Dicionário completo de traduções para Português Brasileiro
TRANSLATIONS = {
    # Ações básicas
    "Step": "Passo", "Steps": "Passos", "Click": "Clique", "Select": "Selecione",
    "Enter": "Digite", "Create": "Criar", "Sign in": "Entrar", "Sign out": "Sair",
    "Sign into": "Entrar em", "Sign in to": "Entrar em", "Log in": "Entrar",
    "Log out": "Sair", "Navigate": "Navegar", "Open": "Abrir", "Close": "Fechar",
    "Save": "Salvar", "Delete": "Excluir", "Edit": "Editar", "View": "Visualizar",
    "Add": "Adicionar", "Remove": "Remover", "Update": "Atualizar", "Submit": "Enviar",
    
    # Termos técnicos
    "Database": "Banco de Dados", "Account": "Conta", "Password": "Senha",
    "Username": "Nome de usuário", "Workspace": "Espaço de Trabalho",
    "Instance": "Instância", "Schema": "Esquema", "Table": "Tabela",
    "Query": "Consulta", "Connection": "Conexão", "Server": "Servidor",
    "Cloud": "Nuvem", "Application": "Aplicação", "Service": "Serviço",
    
    # Títulos e seções
    "Introduction": "Introdução", "Contents": "Conteúdo", "Page": "Página",
    "Guide": "Guia", "Instructor": "Instrutor", "Learner": "Aprendiz",
    "Student": "Aluno", "Administrator": "Administrador", "Admin": "Admin",
    "User": "Usuário", "Credentials": "Credenciais",
    
    # Notas e avisos
    "Note": "Nota", "Warning": "Aviso", "Important": "Importante",
    "Tip": "Dica", "Information": "Informação", "Example": "Exemplo",
    
    # Frases e expressões comuns
    "First Time": "Primeira Vez", "Requesting": "Solicitando",
    "Changing": "Alterando", "Creating": "Criando", "Setting up": "Configurando",
    "Getting Started": "Começando", "Startup": "Inicialização",
    "Autonomous Database": "Autonomous Database", "Cloud Account": "Conta na Nuvem",
    "Oracle Cloud": "Oracle Cloud", "Oracle APEX": "Oracle APEX",
    "For help": "Para obter ajuda", "Please see": "Por favor, consulte",
    "If you": "Se você", "Once": "Uma vez que", "After": "Após",
    "Before": "Antes", "When": "Quando", "To": "Para",
}

# Traduções de frases completas
PHRASE_TRANSLATIONS = {
    r'Introduction\s*': 'Introdução\n',
    r'This document describes': 'Este documento descreve',
    r'instructions for': 'instruções para',
    r'to create tables': 'criar tabelas',
    r'and add data': 'e adicionar dados',
    r'provided by': 'fornecidos pela',
    r'If you and your learners': 'Se você e seus alunos',
    r'are of the legal age': 'têm idade legal',
    r'of adulthood': 'de maioridade',
    r'in your state or country': 'em seu estado ou país',
    r'would like to use': 'gostariam de usar',
    r'you can request': 'você pode solicitar',
    r'For help on': 'Para obter ajuda sobre',
    r'please see': 'por favor, consulte',
    r'on the member hub': 'no hub de membros',
    r'home page': 'página inicial',
    r'and navigate to': 'e navegue até',
    r'Quick Start': 'Início Rápido',
    r'Guide for Instructors': 'Guia para Instrutores',
    r'Guide for Learners': 'Guia para Alunos',
    r'Request personal': 'Solicite sua conta pessoal',
    r'Request student': 'Solicite contas de alunos',
    r'Notify students': 'Notifique os alunos',
    r'they will be receiving': 'que eles receberão',
    r'an email to set up': 'um e-mail para configurar',
    r'their cloud accounts': 'suas contas na nuvem',
    r'Once students have setup': 'Após os alunos configurarem',
    r'see.*Guide to': 'consulte o Guia para',
    r'create.*instance': 'criar a instância',
    r'Once.*is created': 'Após.*ser criado',
    r'see instructions': 'consulte as instruções',
    r'in this guide': 'neste guia',
    r'It is recommended': 'É recomendado',
    r'that students keep': 'que os alunos mantenham',
    r'all passwords associated': 'todas as senhas associadas',
    r'with their': 'com suas',
    r'the same': 'as mesmas',
    r'Look for': 'Procure por',
    r'setup email': 'e-mail de configuração',
    r'set up account': 'configure a conta',
    r'document password': 'documente a senha',
    r'Follow instructor': 'Siga as instruções do instrutor',
    r'for setting up': 'para configurar',
    r'for creating': 'para criar',
    r'Email your instructor': 'Envie ao seu instrutor',
    r'the link to': 'o link para',
    r'Creating.*Workspace': 'Criando Espaço de Trabalho',
    r'Click the Navigation Menu': 'Clique no Menu de Navegação',
    r'top left': 'canto superior esquerdo',
    r'select.*and': 'selecione.*e',
    r'from the list': 'da lista',
    r'If your database is stopped': 'Se seu banco de dados estiver parado',
    r'no activity for': 'sem atividade por',
    r'a period of': 'um período de',
    r'consecutive days': 'dias consecutivos',
    r'see the.*guide': 'consulte o guia',
    r'for instructions on': 'para instruções sobre',
    r'restarting your': 'reiniciar seu',
    r'Click.*View all': 'Clique em.*Ver todos',
    r'Select.*under': 'Selecione.*em',
    r'the Development section': 'a seção Desenvolvimento',
    r'Sign into Administration': 'Entre no Serviço de Administração',
    r'using the password': 'usando a senha',
    r'supplied for': 'fornecida para',
    r'administrator credentials': 'credenciais de administrador',
    r'when creating': 'ao criar',
    r'Given this is your first-time': 'Como esta é sua primeira vez',
    r'entering APEX': 'entrando no APEX',
    r'Select New Schema': 'Selecione Novo Esquema',
    r'For Workspace Name': 'Para o Nome do Espaço de Trabalho',
    r'enter an appropriate name': 'digite um nome apropriado',
    r'Enter a password': 'Digite uma senha',
    r'to be used for': 'a ser usada para',
    r'follow.*guidelines': 'siga as diretrizes',
    r'shown here': 'mostradas aqui',
    r'Click.*link': 'Clique no link',
    r'within the success message': 'dentro da mensagem de sucesso',
    r'If you miss': 'Se você perder',
    r'the above link': 'o link acima',
    r'then to switch': 'então para alternar',
    r'click your admin account': 'clique na sua conta de administrador',
    r'at the top right': 'no canto superior direito',
    r'Sign into your new Workspace': 'Entre em seu novo Espaço de Trabalho',
    r'using credentials': 'usando as credenciais',
    r'established in step': 'estabelecidas no passo',
    r'You will see': 'Você verá',
    r'at the top right': 'no canto superior direito',
    r'Begin using': 'Comece a usar',
    r'Changing your.*Password': 'Alterando sua Senha',
    r'If not already': 'Se ainda não estiver',
    r'sign in with': 'entre com',
    r'established when': 'estabelecido quando',
    r'first creating': 'criando pela primeira vez',
    r'If you need to reset': 'Se você precisar redefinir',
    r'see the.*Guide': 'consulte o Guia',
    r'Once in SQL Developer': 'Uma vez no SQL Developer',
    r'enter the following command': 'digite o seguinte comando',
    r'to reset your password': 'para redefinir sua senha',
    r'alter user': 'alterar usuário',
    r'identified by': 'identificado por',
    r'new password': 'nova senha',
    r'Click the Run button': 'Clique no botão Executar',
    r'you will see a message': 'você verá uma mensagem',
    r'that password has been altered': 'que a senha foi alterada',
    r'You can now log into': 'Agora você pode entrar em',
    r'using the new password': 'usando a nova senha',
    r'Unlocking/Locking': 'Desbloqueando/Bloqueando',
    r'your.*Account': 'sua Conta',
    r'Viewing.*Schemas': 'Visualizando Esquemas',
    r'on Cloud': 'na Nuvem',
    r'Browsing.*Objects': 'Navegando Objetos',
    r'Checking.*Assignments': 'Verificando Tarefas',
    r'from the Script Repository': 'do Repositório de Scripts',
    r'Disable Auto-Commit': 'Desabilitar Auto-Commit',
    r'Sharing your.*Instance': 'Compartilhando sua Instância',
    r'with Learners': 'com Alunos',
}

def translate_to_pt_br(text):
    """Traduz texto completo para Português Brasileiro"""
    # Remove marcadores de página
    text = re.sub(r'=== PÁGINA \d+ ===\s*\n', '', text)
    
    # Remove copyright completamente (linhas inteiras)
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    text = re.sub(r'Copyright ©.*?\n', '', text, flags=re.MULTILINE)
    
    # Remove números de página isolados
    text = re.sub(r'^\d+\s*\n', '', text, flags=re.MULTILINE)
    
    # Remove linhas que são apenas números
    text = re.sub(r'^\d+$', '', text, flags=re.MULTILINE)
    
    # Traduz frases completas primeiro (mais específicas)
    for pattern, replacement in PHRASE_TRANSLATIONS.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.MULTILINE)
    
    # Traduz palavras individuais (preserva termos técnicos conhecidos)
    technical_terms = ['Oracle', 'APEX', 'Autonomous Database', 'SQL Developer', 'OCI', 'MySQL', 'NoSQL']
    for en, pt in TRANSLATIONS.items():
        # Não traduz se for parte de um termo técnico
        if any(term.lower() in en.lower() for term in technical_terms):
            continue
        pattern = r'\b' + re.escape(en) + r'\b'
        text = re.sub(pattern, pt, text, flags=re.IGNORECASE)
    
    # Traduções específicas adicionais
    text = re.sub(r'(\d+)\.\s+([A-Z][^\.]+)', r'Passo \1: \2', text)
    text = re.sub(r'Step\s+(\d+)', r'Passo \1', text, flags=re.IGNORECASE)
    text = re.sub(r'Note:\s*', 'Nota: ', text, flags=re.IGNORECASE)
    text = re.sub(r'Warning:\s*', 'Aviso: ', text, flags=re.IGNORECASE)
    
    # Remove linhas vazias múltiplas
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    return text

def clean_text(text):
    """Limpa e formata o texto"""
    # Remove múltiplas linhas em branco
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = text.strip()
    return text

def get_image_paths(pdf_name, images_dir):
    """Obtém lista de imagens com caminhos corretos"""
    img_dir = os.path.join(images_dir, pdf_name)
    if not os.path.exists(img_dir):
        return []
    
    images = sorted([f for f in os.listdir(img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    # Retorna caminhos relativos corretos
    return [os.path.join("images", pdf_name, img) for img in images]

def generate_html_content(title, content, images, pdf_name, module_name=""):
    """Gera conteúdo HTML para um documento"""
    html = f"""
    <section class="content-section" id="{pdf_name}">
        <h2>{title}</h2>
        <div class="content">
"""
    
    # Processa o conteúdo
    content = clean_text(content)
    content = translate_to_pt_br(content)
    
    # Divide em parágrafos
    paragraphs = re.split(r'\n\s*\n', content)
    
    current_step = None
    step_content = []
    
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        # Remove copyright se ainda estiver presente
        if 'Copyright' in para or 'trademarks' in para:
            continue
        
        # Identifica passos numerados
        step_match = re.match(r'^Passo\s+(\d+):\s*(.+)$', para, re.DOTALL)
        if step_match:
            if current_step:
                html += f'            <div class="step-box">\n'
                html += f'                <h4>Passo {current_step}</h4>\n'
                html += f'                <div class="step-content">\n'
                for line in step_content:
                    if line.strip() and 'Copyright' not in line:
                        html += f'                    <p>{line}</p>\n'
                html += f'                </div>\n'
                html += f'            </div>\n'
            
            current_step = step_match.group(1)
            step_content = [step_match.group(2).strip()]
            continue
        
        # Se estamos dentro de um passo, adiciona ao conteúdo do passo
        if current_step:
            if para.strip() and 'Copyright' not in para:
                step_content.append(para)
            continue
        
        # Identifica títulos de seção
        if re.match(r'^\d+\.\s+[A-Z]', para) and len(para) < 150:
            title_text = re.sub(r'^\d+\.\s+', '', para)
            html += f'            <h3>{title_text}</h3>\n'
        # Identifica notas
        elif para.startswith('Nota:') or para.startswith('Note:'):
            note_content = re.sub(r'^(Nota|Note):\s*', '', para, flags=re.IGNORECASE)
            html += f'            <div class="note-box">\n'
            html += f'                <strong>📝 Nota:</strong> {note_content}\n'
            html += f'            </div>\n'
        # Identifica avisos
        elif para.startswith('Aviso:') or para.startswith('Warning:'):
            warning_content = re.sub(r'^(Aviso|Warning):\s*', '', para, flags=re.IGNORECASE)
            html += f'            <div class="warning-box">\n'
            html += f'                <strong>⚠️ Aviso:</strong> {warning_content}\n'
            html += f'            </div>\n'
        # Identifica listas
        elif re.match(r'^[\d•\-\*]\s+', para):
            html += '            <ul class="content-list">\n'
            items = re.split(r'\n(?=[\d•\-\*]\s+)', para)
            for item in items:
                item = re.sub(r'^[\d•\-\*]\s+', '', item).strip()
                if item:
                    html += f'                <li>{item}</li>\n'
            html += '            </ul>\n'
        # Parágrafo normal
        else:
            html += f'            <p>{para}</p>\n'
    
    # Finaliza último passo se houver
    if current_step:
        html += f'            <div class="step-box">\n'
        html += f'                <h4>Passo {current_step}</h4>\n'
        html += f'                <div class="step-content">\n'
        for line in step_content:
            html += f'                    <p>{line}</p>\n'
        html += f'                </div>\n'
        html += f'            </div>\n'
    
    # Adiciona imagens relacionadas
    if images:
        html += '            <div class="images-gallery">\n'
        html += '                <h4>🖼️ Imagens de Referência</h4>\n'
        html += '                <div class="images-grid">\n'
        for img_path in images:
            html += f'                    <div class="image-container">\n'
            html += f'                        <img src="{img_path}" alt="Imagem do guia" class="guide-image" loading="lazy" onerror="this.style.display=\'none\'" />\n'
            html += f'                    </div>\n'
        html += '                </div>\n'
        html += '            </div>\n'
    
    html += """
        </div>
    </section>
"""
    return html

# Estrutura de módulos do treinamento
MODULES = {
    "Módulo 1: Introdução": {
        "docs": ["introducao", "comecando"]
    },
    "Módulo 2: Autonomous Database": {
        "docs": ["5-autonomous-database-startup-guide"]
    },
    "Módulo 3: Oracle APEX - Fundamentos": {
        "docs": ["1-apex_instructor_guide"]
    },
    "Módulo 4: Oracle APEX - Aplicações": {
        "docs": ["2-apex_creating-a-simple-autonomous-database-application-in-oracle-apex"]
    },
    "Módulo 5: Oracle APEX - Administração": {
        "docs": [
            "3-apex_transfer_schema_data_and_applications_in_apex",
            "4-apex_sharing_autonomous_database_instance_with_learners_using_apex"
        ]
    },
    "Módulo 6: SQL Developer": {
        "docs": ["6-sql-developer-startup-guide"]
    },
    "Módulo 7: AgentAI": {
        "docs": ["7-autonomous-database-com-agentai"]
    }
}

def generate_main_html(documents_data):
    """Gera o arquivo HTML principal com menu lateral"""
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Programa Oracle Academy - Material de Aula TDS 2026</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        :root {{
            --primary-color: #F80000;
            --secondary-color: #FF6B35;
            --bg-color: #f5f7fa;
            --sidebar-width: 280px;
            --header-height: 80px;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.8;
            color: #333;
            background: var(--bg-color);
            overflow-x: hidden;
        }}
        
        /* Header */
        header {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            height: var(--header-height);
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            color: white;
            padding: 0 20px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
            z-index: 1000;
        }}
        
        header h1 {{
            font-size: 1.8em;
            font-weight: 600;
        }}
        
        header .subtitle {{
            font-size: 0.9em;
            opacity: 0.9;
        }}
        
        .menu-toggle {{
            display: none;
            background: none;
            border: none;
            color: white;
            font-size: 1.5em;
            cursor: pointer;
            padding: 10px;
        }}
        
        /* Sidebar */
        .sidebar {{
            position: fixed;
            left: 0;
            top: var(--header-height);
            width: var(--sidebar-width);
            height: calc(100vh - var(--header-height));
            background: white;
            box-shadow: 2px 0 10px rgba(0,0,0,0.1);
            overflow-y: auto;
            z-index: 999;
            transition: transform 0.3s ease;
        }}
        
        .sidebar::-webkit-scrollbar {{
            width: 8px;
        }}
        
        .sidebar::-webkit-scrollbar-track {{
            background: #f1f1f1;
        }}
        
        .sidebar::-webkit-scrollbar-thumb {{
            background: var(--primary-color);
            border-radius: 4px;
        }}
        
        .sidebar-menu {{
            padding: 20px 0;
        }}
        
        .module-group {{
            margin-bottom: 10px;
        }}
        
        .module-title {{
            padding: 12px 20px;
            background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-color) 100%);
            color: white;
            font-weight: 600;
            font-size: 0.95em;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .module-title:hover {{
            opacity: 0.9;
        }}
        
        .module-title::after {{
            content: '▼';
            font-size: 0.8em;
            transition: transform 0.3s;
        }}
        
        .module-title.collapsed::after {{
            transform: rotate(-90deg);
        }}
        
        .module-items {{
            background: #f8f9fa;
            max-height: 1000px;
            overflow: hidden;
            transition: max-height 0.3s ease;
        }}
        
        .module-items.collapsed {{
            max-height: 0;
        }}
        
        .menu-item {{
            display: block;
            padding: 12px 20px 12px 40px;
            color: #333;
            text-decoration: none;
            border-left: 3px solid transparent;
            transition: all 0.3s;
        }}
        
        .menu-item:hover {{
            background: #e9ecef;
            border-left-color: var(--primary-color);
            color: var(--primary-color);
        }}
        
        .menu-item.active {{
            background: #fff3cd;
            border-left-color: var(--secondary-color);
            color: var(--primary-color);
            font-weight: 600;
        }}
        
        /* Main Content */
        .main-content {{
            margin-left: var(--sidebar-width);
            margin-top: var(--header-height);
            padding: 40px;
            max-width: 1200px;
        }}
        
        .content-section {{
            background: white;
            padding: 40px;
            margin-bottom: 40px;
            border-radius: 8px;
            box-shadow: 0 3px 15px rgba(0,0,0,0.1);
            border-top: 4px solid var(--primary-color);
        }}
        
        .content-section h2 {{
            color: var(--primary-color);
            font-size: 2.2em;
            margin-bottom: 30px;
            padding-bottom: 15px;
            border-bottom: 3px solid var(--primary-color);
        }}
        
        .content-section h3 {{
            color: var(--secondary-color);
            font-size: 1.6em;
            margin-top: 35px;
            margin-bottom: 20px;
            border-left: 4px solid var(--secondary-color);
            padding-left: 15px;
        }}
        
        .content-section h4 {{
            color: #666;
            font-size: 1.3em;
            margin-top: 25px;
            margin-bottom: 15px;
        }}
        
        .content p {{
            margin-bottom: 18px;
            text-align: justify;
            font-size: 1.05em;
        }}
        
        .content-list {{
            margin: 20px 0;
            padding-left: 40px;
        }}
        
        .content-list li {{
            margin: 10px 0;
            line-height: 1.8;
        }}
        
        .step-box {{
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border-left: 5px solid #ffc107;
            padding: 25px;
            margin: 30px 0;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .step-box h4 {{
            color: #856404;
            margin-top: 0;
            margin-bottom: 15px;
            font-size: 1.4em;
        }}
        
        .step-content p {{
            margin-bottom: 12px;
        }}
        
        .note-box {{
            background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
            border-left: 5px solid #0c5460;
            padding: 20px;
            margin: 25px 0;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .warning-box {{
            background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
            border-left: 5px solid #dc3545;
            padding: 20px;
            margin: 25px 0;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .images-gallery {{
            margin: 40px 0;
            padding: 30px;
            background: #f8f9fa;
            border-radius: 8px;
        }}
        
        .images-gallery h4 {{
            color: var(--primary-color);
            margin-bottom: 25px;
            text-align: center;
        }}
        
        .images-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }}
        
        .image-container {{
            text-align: center;
        }}
        
        .guide-image {{
            max-width: 100%;
            height: auto;
            border: 2px solid #ddd;
            border-radius: 8px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.15);
            transition: transform 0.3s;
            cursor: pointer;
        }}
        
        .guide-image:hover {{
            transform: scale(1.05);
            box-shadow: 0 6px 15px rgba(0,0,0,0.25);
        }}
        
        footer {{
            text-align: center;
            padding: 30px;
            margin-top: 60px;
            border-top: 3px solid #eee;
            color: #666;
            background: white;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .menu-toggle {{
                display: block;
            }}
            
            .sidebar {{
                transform: translateX(-100%);
            }}
            
            .sidebar.open {{
                transform: translateX(0);
            }}
            
            .main-content {{
                margin-left: 0;
                padding: 20px;
            }}
            
            .content-section {{
                padding: 20px;
            }}
        }}
        
        @media print {{
            .sidebar {{
                display: none;
            }}
            
            .main-content {{
                margin-left: 0;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <div>
            <h1>🚀 Programa Oracle Academy</h1>
            <div class="subtitle">Material de Aula - Turmas TDS Agosto 2026 | Início: Fevereiro 2026</div>
        </div>
        <button class="menu-toggle" onclick="toggleSidebar()">☰</button>
    </header>
    
    <nav class="sidebar" id="sidebar">
        <div class="sidebar-menu">
"""
    
    # Gera menu lateral por módulos
    doc_map = {doc['name']: doc for doc in documents_data}
    
    for module_name, module_data in MODULES.items():
        html += f'            <div class="module-group">\n'
        html += f'                <div class="module-title" onclick="toggleModule(this)">{module_name}</div>\n'
        html += f'                <div class="module-items">\n'
        
        for doc_id in module_data['docs']:
            # Encontra o documento correspondente
            doc = None
            for d in documents_data:
                if d['name'] == doc_id or doc_id in d['name']:
                    doc = d
                    break
            
            if doc:
                html += f'                    <a href="#{doc["name"]}" class="menu-item" onclick="setActive(this)">{doc["title"]}</a>\n'
        
        html += '                </div>\n'
        html += '            </div>\n'
    
    html += """        </div>
    </nav>
    
    <main class="main-content">
"""
    
    # Adiciona conteúdo de cada documento
    for doc in documents_data:
        html += generate_html_content(doc['title'], doc['content'], doc['images'], doc['name'])
    
    html += """
        <footer>
            <p><strong>Material desenvolvido para o Programa Oracle Academy - Turmas TDS 2026</strong></p>
            <p>Oracle Academy Cloud Program - Oracle Corporation</p>
            <p style="margin-top: 15px; font-size: 0.9em;">Gerado em: """ + datetime.now().strftime('%d/%m/%Y às %H:%M') + """</p>
        </footer>
    </main>
    
    <script>
        function toggleSidebar() {
            document.getElementById('sidebar').classList.toggle('open');
        }
        
        function toggleModule(element) {
            const items = element.nextElementSibling;
            element.classList.toggle('collapsed');
            items.classList.toggle('collapsed');
        }
        
        function setActive(element) {
            document.querySelectorAll('.menu-item').forEach(item => {
                item.classList.remove('active');
            });
            element.classList.add('active');
            
            // Fecha sidebar no mobile após clicar
            if (window.innerWidth <= 768) {
                document.getElementById('sidebar').classList.remove('open');
            }
        }
        
        // Marca item ativo ao rolar
        window.addEventListener('scroll', () => {
            const sections = document.querySelectorAll('.content-section');
            const menuItems = document.querySelectorAll('.menu-item');
            
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.pageYOffset >= sectionTop - 200) {
                    current = section.getAttribute('id');
                }
            });
            
            menuItems.forEach(item => {
                item.classList.remove('active');
                if (item.getAttribute('href') === '#' + current) {
                    item.classList.add('active');
                }
            });
        });
        
        // Smooth scroll
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    </script>
</body>
</html>
"""
    
    return html

def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador Completo de Material HTML - Oracle Academy")
    print("Versão: Português Brasileiro com Menu Lateral")
    print("=" * 70)
    print("\n🔄 Gerando material HTML completo...\n")
    
    # Configurações
    extracted_dir = "material_extraido"
    images_dir = os.path.join(extracted_dir, "images")
    output_dir = "material_html"
    os.makedirs(output_dir, exist_ok=True)
    
    # Mapeamento de títulos em português
    titles_pt = {
        "1-APEX_Instructor_Guide": "Guia do Instrutor Oracle APEX",
        "2-APEX_Creating a simple Autonomous Database application in Oracle APEX": "Criando uma Aplicação Simples de Autonomous Database no Oracle APEX",
        "3-APEX_Transfer_Schema_Data_and_Applications_In_Apex": "Transferindo Schema, Dados e Aplicações no Oracle APEX",
        "4-APEX_Sharing_Autonomous_Database_Instance_with_Learners_Using_APEX": "Compartilhando Instância de Autonomous Database com Alunos Usando Oracle APEX",
        "5-Autonomous Database Startup Guide": "Guia de Inicialização do Autonomous Database",
        "6-SQL Developer Startup Guide": "Guia de Inicialização do SQL Developer",
        "7-Autonomous Database com AgentAI": "Autonomous Database com AgentAI"
    }
    
    documents_data = []
    
    # Processa cada PDF extraído
    pdf_files = [
        "1-APEX_Instructor_Guide",
        "2-APEX_Creating a simple Autonomous Database application in Oracle APEX",
        "3-APEX_Transfer_Schema_Data_and_Applications_In_Apex",
        "4-APEX_Sharing_Autonomous_Database_Instance_with_Learners_Using_APEX",
        "5-Autonomous Database Startup Guide",
        "6-SQL Developer Startup Guide",
        "7-Autonomous Database com AgentAI"
    ]
    
    for pdf_name in pdf_files:
        text_file = os.path.join(extracted_dir, f"{pdf_name}_texto_extraido.txt")
        
        if os.path.exists(text_file):
            print(f"✓ Processando: {pdf_name}")
            
            # Lê o conteúdo
            with open(text_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Obtém imagens
            images = get_image_paths(pdf_name, images_dir)
            
            # Normaliza nome para ID
            doc_id = pdf_name.replace(' ', '-').lower().replace('_', '-')
            
            # Adiciona aos documentos
            title = titles_pt.get(pdf_name, pdf_name)
            documents_data.append({
                'name': doc_id,
                'title': title,
                'content': content,
                'images': images
            })
            print(f"  → {len(images)} imagens encontradas")
    
    # Adiciona conteúdo dos arquivos .md
    print("\n📄 Processando arquivos Markdown...")
    
    # README.md
    if os.path.exists("README.md"):
        with open("README.md", 'r', encoding='utf-8') as f:
            readme_content = f.read()
        documents_data.insert(0, {
            'name': 'introducao',
            'title': 'Introdução - Sobre o Oracle Academy Cloud Program',
            'content': readme_content,
            'images': []
        })
        print("  ✓ README.md adicionado")
    
    # 0-GettingStartedwiththeOracleAcademyCloudProgram.md
    if os.path.exists("0-GettingStartedwiththeOracleAcademyCloudProgram.md"):
        with open("0-GettingStartedwiththeOracleAcademyCloudProgram.md", 'r', encoding='utf-8') as f:
            getting_started = f.read()
        documents_data.insert(1, {
            'name': 'comecando',
            'title': 'Começando com o Oracle Academy Cloud Program',
            'content': getting_started,
            'images': []
        })
        print("  ✓ 0-GettingStartedwiththeOracleAcademyCloudProgram.md adicionado")
    
    # Gera HTML principal
    print("\n🎨 Gerando arquivo HTML com menu lateral...")
    html_content = generate_main_html(documents_data)
    
    # Salva o arquivo HTML
    output_file = os.path.join(output_dir, "index.html")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Copia imagens para o diretório de saída
    print("📸 Copiando imagens...")
    output_images_dir = os.path.join(output_dir, "images")
    if os.path.exists(images_dir):
        if os.path.exists(output_images_dir):
            shutil.rmtree(output_images_dir)
        shutil.copytree(images_dir, output_images_dir)
        print(f"  ✓ {sum(len(files) for _, _, files in os.walk(output_images_dir))} imagens copiadas")
    
    print("\n" + "=" * 70)
    print("✅ Material HTML gerado com sucesso!")
    print("=" * 70)
    print(f"\n📄 Arquivo principal: {output_file}")
    print(f"📚 Total de documentos: {len(documents_data)}")
    print(f"🖼️  Total de imagens: {sum(len(doc['images']) for doc in documents_data)}")
    print(f"\n🌐 Abra o arquivo {output_file} no navegador para visualizar o material.")
    print("   O material possui menu lateral navegável e está 100% em Português Brasileiro!")
    print("\n")

if __name__ == "__main__":
    main()

