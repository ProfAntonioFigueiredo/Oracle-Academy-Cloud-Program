#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Perfeito do Guia APEX - Replica o PDF página por página
Foco: 1-APEX_Instructor_Guide.pdf
"""

import os
import re
from pypdf import PdfReader
from pathlib import Path
from datetime import datetime

# Dicionário de traduções específicas para o guia APEX
TRANSLATIONS = {
    # Títulos principais
    "Introduction": "Introdução",
    "Contents": "Índice",
    "Page": "Página",
    
    # Seções
    "Using Oracle Academy Cloud Program Oracle APEX on Autonomous Database": 
        "Usando Oracle Academy Cloud Program Oracle APEX em Autonomous Database",
    "Using Oracle Academy APEX": "Usando Oracle Academy APEX",
    "Content for all APEX environments": "Conteúdo para todos os ambientes APEX",
    
    # Ações
    "Requesting": "Solicitando",
    "First Time Logging in to": "Primeira Vez Entrando em",
    "Changing your": "Alterando sua",
    "Unlocking/Locking": "Desbloqueando/Bloqueando",
    "Viewing": "Visualizando",
    "Browsing": "Navegando",
    "Checking": "Verificando",
    "Disable": "Desabilitar",
    "Sharing": "Compartilhando",
    "How to add": "Como adicionar",
    
    # Instruções
    "Click": "Clique",
    "Select": "Selecione",
    "Enter": "Digite",
    "Sign into": "Entre em",
    "Sign in to": "Entre em",
    "Sign in with": "Entre com",
    "Create": "Criar",
    "View all": "Ver todos",
    "Log Out": "Sair",
    "Log out": "Sair",
    
    # Termos
    "Oracle Cloud Account": "Conta Oracle Cloud",
    "Oracle Cloud": "Oracle Cloud",
    "Autonomous Database": "Autonomous Database",
    "APEX": "APEX",
    "Workspace": "Espaço de Trabalho",
    "Schema": "Esquema",
    "Password": "Senha",
    "Username": "Nome de usuário",
    "Administrator": "Administrador",
    "Admin": "Admin",
    "Instructor": "Instrutor",
    "Learner": "Aluno",
    "Student": "Aluno",
    "Note": "Nota",
    "Warning": "Aviso",
}

def translate_text(text):
    """Traduz texto mantendo estrutura"""
    # Remove copyright
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    
    # Traduz termos
    for en, pt in TRANSLATIONS.items():
        text = re.sub(r'\b' + re.escape(en) + r'\b', pt, text, flags=re.IGNORECASE)
    
    # Traduções específicas de frases - mais completas
    replacements = [
        # Títulos principais
        (r'Requesting Oracle Academy Cloud Program Oracle APEX accounts', 
         'Solicitando Contas Oracle APEX do Oracle Academy Cloud Program'),
        (r'First Time Logging in to Oracle APEX – on an Autonomous Database',
         'Primeira Vez Entrando no Oracle APEX – em um Autonomous Database'),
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
        
        # Outras traduções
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
    ]
    
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.MULTILINE)
    
    return text

def extract_page_content(pdf_path, page_num):
    """Extrai conteúdo de uma página específica"""
    reader = PdfReader(pdf_path)
    if page_num >= len(reader.pages):
        return None, []
    
    page = reader.pages[page_num]
    
    # Extrai texto
    text = page.extract_text()
    
    # Extrai imagens
    images = []
    try:
        if '/XObject' in page['/Resources']:
            xObject = page['/Resources']['/XObject'].get_object()
            for obj in xObject:
                if xObject[obj]['/Subtype'] == '/Image':
                    try:
                        data = xObject[obj].get_data()
                        if xObject[obj]['/Filter'] == '/DCTDecode':
                            ext = '.jpg'
                        else:
                            ext = '.png'
                        
                        img_filename = f"page{page_num+1}_img{len(images)+1}{ext}"
                        images.append({
                            'filename': img_filename,
                            'data': data,
                            'ext': ext
                        })
                    except:
                        pass
    except:
        pass
    
    return text, images

def get_toc_from_text(text):
    """Extrai índice do texto"""
    toc = []
    lines = text.split('\n')
    
    # Procura por padrões de índice
    for line in lines:
        # Padrão: "1. Título ........................................ 2"
        match = re.match(r'(\d+)\.\s+(.+?)\s+\.{3,}\s+(\d+)', line)
        if match:
            toc.append({
                'num': match.group(1),
                'title': match.group(2).strip(),
                'page': int(match.group(3))
            })
    
    return toc

def generate_html_page(page_num, page_text, images, images_dir):
    """Gera HTML para uma página específica - Replica estrutura do PDF"""
    # Limpa texto
    page_text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', page_text, flags=re.DOTALL)
    page_text = re.sub(r'^\d+\s*$', '', page_text, flags=re.MULTILINE)
    
    # Traduz texto
    page_text = translate_text(page_text)
    
    html = f'        <div class="pdf-page" id="page-{page_num+1}">\n'
    html += f'            <div class="page-header">\n'
    html += f'                <span class="page-number">Página {page_num+1}</span>\n'
    html += f'            </div>\n'
    html += f'            <div class="page-content">\n'
    
    # Processa o texto mantendo a estrutura original do PDF
    lines = page_text.split('\n')
    img_index = 0
    in_step = False
    current_step_num = None
    step_lines = []
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            i += 1
            continue
        
        # Título de seção principal (ex: "2. First Time Logging in to...")
        section_match = re.match(r'^(\d+)\.\s+([A-Z][^\.]+(?:\.\.\.|$))', line)
        if section_match and len(line) > 20:
            if in_step:
                # Finaliza passo anterior
                html += f'                <div class="step">\n'
                html += f'                    <span class="step-number">{current_step_num}.</span>\n'
                html += f'                    <div class="step-content">\n'
                for sl in step_lines:
                    if sl.strip():
                        html += f'                        <p>{sl}</p>\n'
                html += f'                    </div>\n'
                html += f'                </div>\n'
                # Adiciona imagem após o passo
                if img_index < len(images):
                    img_path = f"images/{images[img_index]['filename']}"
                    html += f'                <div class="step-image">\n'
                    html += f'                    <img src="{img_path}" alt="Imagem do passo {current_step_num}" />\n'
                    html += f'                </div>\n'
                    img_index += 1
                in_step = False
                step_lines = []
            
            html += f'                <h3 class="section-title">\n'
            html += f'                    <span class="section-number">{section_match.group(1)}.</span>\n'
            html += f'                    <span class="section-text">{section_match.group(2).strip()}</span>\n'
            html += f'                </h3>\n'
            i += 1
            continue
        
        # Subtítulo (ex: "Creating APEX Cloud Workspace:")
        if line.endswith(':') and not line.startswith('http'):
            if in_step:
                # Finaliza passo anterior
                html += f'                <div class="step">\n'
                html += f'                    <span class="step-number">{current_step_num}.</span>\n'
                html += f'                    <div class="step-content">\n'
                for sl in step_lines:
                    if sl.strip():
                        html += f'                        <p>{sl}</p>\n'
                html += f'                    </div>\n'
                html += f'                </div>\n'
                if img_index < len(images):
                    img_path = f"images/{images[img_index]['filename']}"
                    html += f'                <div class="step-image">\n'
                    html += f'                    <img src="{img_path}" alt="Imagem do passo {current_step_num}" />\n'
                    html += f'                </div>\n'
                    img_index += 1
                in_step = False
                step_lines = []
            
            html += f'                <h4 class="subsection-title">{line}</h4>\n'
            i += 1
            continue
        
        # Passo numerado (ex: "1. Sign into your Oracle Cloud Account.")
        step_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        if step_match:
            if in_step:
                # Finaliza passo anterior
                html += f'                <div class="step">\n'
                html += f'                    <span class="step-number">{current_step_num}.</span>\n'
                html += f'                    <div class="step-content">\n'
                for sl in step_lines:
                    if sl.strip():
                        html += f'                        <p>{sl}</p>\n'
                html += f'                    </div>\n'
                html += f'                </div>\n'
                # Adiciona imagem após o passo
                if img_index < len(images):
                    img_path = f"images/{images[img_index]['filename']}"
                    html += f'                <div class="step-image">\n'
                    html += f'                    <img src="{img_path}" alt="Imagem do passo {current_step_num}" />\n'
                    html += f'                </div>\n'
                    img_index += 1
            
            # Inicia novo passo
            current_step_num = step_match.group(1)
            step_text = step_match.group(2).strip()
            in_step = True
            step_lines = [step_text]
            i += 1
            
            # Verifica se há mais linhas do mesmo passo
            while i < len(lines):
                next_line = lines[i].strip()
                if not next_line:
                    i += 1
                    continue
                # Se é outro passo ou seção, para
                if re.match(r'^\d+\.\s+', next_line) or next_line.endswith(':'):
                    break
                # Se é nota, adiciona e continua
                if next_line.startswith('Nota:') or next_line.startswith('Note:'):
                    step_lines.append(next_line)
                    i += 1
                    continue
                # Adiciona ao passo atual
                step_lines.append(next_line)
                i += 1
            continue
        
        # Nota
        if line.startswith('Nota:') or line.startswith('Note:'):
            note_text = re.sub(r'^(Nota|Note):\s*', '', line, flags=re.IGNORECASE)
            html += f'                <div class="note-box">\n'
            html += f'                    <strong>📝 Nota:</strong> {note_text}\n'
            html += f'                </div>\n'
            i += 1
            continue
        
        # Texto normal
        if in_step:
            step_lines.append(line)
        else:
            html += f'                <p>{line}</p>\n'
        i += 1
    
    # Finaliza último passo se houver
    if in_step:
        html += f'                <div class="step">\n'
        html += f'                    <span class="step-number">{current_step_num}.</span>\n'
        html += f'                    <div class="step-content">\n'
        for sl in step_lines:
            if sl.strip():
                html += f'                        <p>{sl}</p>\n'
        html += f'                    </div>\n'
        html += f'                </div>\n'
        if img_index < len(images):
            img_path = f"images/{images[img_index]['filename']}"
            html += f'                <div class="step-image">\n'
            html += f'                    <img src="{img_path}" alt="Imagem do passo {current_step_num}" />\n'
            html += f'                </div>\n'
            img_index += 1
    
    # Adiciona imagens restantes
    while img_index < len(images):
        img_path = f"images/{images[img_index]['filename']}"
        html += f'                <div class="page-image">\n'
        html += f'                    <img src="{img_path}" alt="Imagem da página {page_num+1}" />\n'
        html += f'                </div>\n'
        img_index += 1
    
    html += '            </div>\n'
    html += '        </div>\n'
    
    return html, images

def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador Perfeito do Guia APEX - Replicação Página por Página")
    print("=" * 70)
    print("\n📄 Processando: 1-APEX_Instructor_Guide.pdf\n")
    
    pdf_path = "1-APEX_Instructor_Guide.pdf"
    if not os.path.exists(pdf_path):
        print(f"❌ Erro: Arquivo {pdf_path} não encontrado!")
        return
    
    # Lê o PDF
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"✓ PDF carregado: {total_pages} páginas\n")
    
    # Diretórios
    output_dir = "material_html/apex_guide"
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    # Extrai índice da primeira página
    first_page_text = reader.pages[0].extract_text()
    toc = get_toc_from_text(first_page_text)
    
    print(f"✓ Índice extraído: {len(toc)} seções\n")
    
    # Gera HTML
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Guia do Instrutor Oracle APEX - Oracle Academy</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.8;
            color: #333;
            background: #f5f5f5;
        }}
        
        .container {{
            max-width: 1000px;
            margin: 0 auto;
            background: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }}
        
        header {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        header h1 {{
            font-size: 2em;
            margin-bottom: 10px;
        }}
        
        .toc {{
            background: #f8f9fa;
            padding: 30px;
            border-bottom: 3px solid #F80000;
        }}
        
        .toc h2 {{
            color: #F80000;
            margin-bottom: 20px;
            font-size: 1.5em;
        }}
        
        .toc-list {{
            list-style: none;
            columns: 2;
            column-gap: 30px;
        }}
        
        .toc-item {{
            margin: 10px 0;
            break-inside: avoid;
        }}
        
        .toc-item a {{
            color: #333;
            text-decoration: none;
            display: flex;
            justify-content: space-between;
            padding: 8px 12px;
            border-radius: 4px;
            transition: background 0.3s;
        }}
        
        .toc-item a:hover {{
            background: #e9ecef;
            color: #F80000;
        }}
        
        .toc-page {{
            color: #666;
            font-weight: bold;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .pdf-page {{
            margin-bottom: 50px;
            page-break-after: always;
            border-bottom: 2px dashed #ddd;
            padding-bottom: 30px;
        }}
        
        .page-header {{
            text-align: right;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 1px solid #eee;
        }}
        
        .page-number {{
            color: #666;
            font-size: 0.9em;
            font-weight: bold;
        }}
        
        .page-content {{
            line-height: 2;
        }}
        
        .section-title {{
            display: flex;
            align-items: start;
            margin: 30px 0 20px 0;
            padding: 15px;
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border-left: 5px solid #ffc107;
            border-radius: 4px;
        }}
        
        .section-number {{
            font-weight: bold;
            color: #856404;
            margin-right: 10px;
            font-size: 1.1em;
        }}
        
        .section-text {{
            color: #333;
            font-size: 1.2em;
            font-weight: 600;
        }}
        
        .step {{
            display: flex;
            align-items: start;
            margin: 20px 0;
            padding: 15px;
            background: #f8f9fa;
            border-left: 4px solid #F80000;
            border-radius: 4px;
        }}
        
        .step-number {{
            font-weight: bold;
            color: #F80000;
            margin-right: 10px;
            font-size: 1.1em;
            min-width: 30px;
        }}
        
        .step-text {{
            flex: 1;
            color: #333;
        }}
        
        .step-image, .page-image {{
            margin: 20px 0;
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 8px;
        }}
        
        .step-image img, .page-image img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .note-box {{
            background: #d1ecf1;
            border-left: 4px solid #0c5460;
            padding: 15px;
            margin: 20px 0;
            border-radius: 4px;
        }}
        
        .note-box strong {{
            color: #0c5460;
        }}
        
        p {{
            margin: 15px 0;
            text-align: justify;
        }}
        
        @media print {{
            .pdf-page {{
                page-break-after: always;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Guia do Instrutor Oracle APEX</h1>
            <p>Oracle Academy Cloud Program</p>
        </header>
        
        <div class="toc">
            <h2>Índice</h2>
            <ul class="toc-list">
"""
    
    # Adiciona índice
    for item in toc:
        html += f'                <li class="toc-item">\n'
        html += f'                    <a href="#page-{item["page"]}">\n'
        html += f'                        <span>{item["num"]}. {item["title"]}</span>\n'
        html += f'                        <span class="toc-page">Pág. {item["page"]}</span>\n'
        html += f'                    </a>\n'
        html += f'                </li>\n'
    
    html += """            </ul>
        </div>
        
        <div class="content">
"""
    
    # Processa cada página
    all_images = []
    for page_num in range(total_pages):
        print(f"  Processando página {page_num+1}/{total_pages}...", end='\r')
        
        page = reader.pages[page_num]
        page_text = page.extract_text()
        
        # Extrai imagens da página
        page_images = []
        try:
            if '/XObject' in page['/Resources']:
                xObject = page['/Resources']['/XObject'].get_object()
                for obj in xObject:
                    if xObject[obj]['/Subtype'] == '/Image':
                        try:
                            data = xObject[obj].get_data()
                            if xObject[obj]['/Filter'] == '/DCTDecode':
                                ext = '.jpg'
                            else:
                                ext = '.png'
                            
                            img_filename = f"page{page_num+1}_img{len(page_images)+1}{ext}"
                            img_path = os.path.join(images_dir, img_filename)
                            
                            with open(img_path, 'wb') as f:
                                f.write(data)
                            
                            page_images.append({
                                'filename': img_filename,
                                'path': f"images/{img_filename}"
                            })
                        except Exception as e:
                            print(f"\nErro ao extrair imagem: {e}")
        except:
            pass
        
        # Gera HTML da página
        page_html, _ = generate_html_page(page_num, page_text, page_images, "images")
        html += page_html
        
        all_images.extend(page_images)
    
    print(f"\n✓ {total_pages} páginas processadas")
    print(f"✓ {len(all_images)} imagens extraídas\n")
    
    html += """        </div>
    </div>
    
    <script>
        // Smooth scroll para links do índice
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
    
    # Salva HTML
    output_file = os.path.join(output_dir, "index.html")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print("=" * 70)
    print("✅ Guia APEX gerado com sucesso!")
    print("=" * 70)
    print(f"\n📄 Arquivo: {output_file}")
    print(f"📚 Páginas: {total_pages}")
    print(f"🖼️  Imagens: {len(all_images)}")
    print(f"\n🌐 Abra o arquivo no navegador para visualizar!")

if __name__ == "__main__":
    main()

