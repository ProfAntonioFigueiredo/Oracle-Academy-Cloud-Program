#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Melhorado de Material HTML em Português para o Programa Oracle Academy
Versão aprimorada com melhor tradução e organização de conteúdo
"""

import os
import re
from pathlib import Path
from datetime import datetime

# Dicionário expandido de traduções
TRANSLATIONS = {
    # Comandos e ações
    "Step": "Passo", "Steps": "Passos", "Click": "Clique", "Select": "Selecione",
    "Enter": "Digite", "Create": "Criar", "Sign in": "Entrar", "Sign out": "Sair",
    "Sign into": "Entrar em", "Sign in to": "Entrar em", "Log in": "Entrar",
    "Log out": "Sair", "Navigate": "Navegar", "Open": "Abrir", "Close": "Fechar",
    "Save": "Salvar", "Delete": "Excluir", "Edit": "Editar", "View": "Visualizar",
    
    # Termos técnicos
    "Database": "Banco de Dados", "Account": "Conta", "Password": "Senha",
    "Username": "Nome de usuário", "Workspace": "Espaço de Trabalho",
    "Instance": "Instância", "Schema": "Esquema", "Table": "Tabela",
    "Query": "Consulta", "Connection": "Conexão", "Server": "Servidor",
    
    # Títulos e seções
    "Introduction": "Introdução", "Contents": "Conteúdo", "Page": "Página",
    "Guide": "Guia", "Instructor": "Instrutor", "Learner": "Aprendiz",
    "Student": "Aluno", "Administrator": "Administrador", "Admin": "Admin",
    
    # Notas e avisos
    "Note": "Nota", "Warning": "Aviso", "Important": "Importante",
    "Tip": "Dica", "Information": "Informação", "Example": "Exemplo",
    
    # Frases comuns
    "First Time": "Primeira Vez", "Requesting": "Solicitando",
    "Changing": "Alterando", "Creating": "Criando", "Setting up": "Configurando",
    "Getting Started": "Começando", "Startup": "Inicialização",
    "Autonomous Database": "Autonomous Database", "Cloud Account": "Conta na Nuvem",
    "Oracle Cloud": "Oracle Cloud", "Oracle APEX": "Oracle APEX",
}

def translate_text(text):
    """Traduz texto do inglês para português com melhorias"""
    # Primeiro, traduz termos específicos
    for en, pt in TRANSLATIONS.items():
        # Substitui palavras inteiras preservando maiúsculas
        pattern = r'\b' + re.escape(en) + r'\b'
        text = re.sub(pattern, pt, text, flags=re.IGNORECASE)
    
    # Traduções de frases comuns
    phrase_translations = {
        r'Requesting (.+?) accounts': r'Solicitando contas \1',
        r'First Time Logging in to': r'Primeira Vez Entrando em',
        r'Changing your (.+?) Password': r'Alterando sua Senha \1',
        r'Creating (.+?)': r'Criando \1',
        r'Sign into (.+?)': r'Entrar em \1',
        r'Sign in to (.+?)': r'Entrar em \1',
        r'Click (.+?)': r'Clique em \1',
        r'Select (.+?)': r'Selecione \1',
        r'Enter (.+?)': r'Digite \1',
    }
    
    for pattern, replacement in phrase_translations.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    
    return text

def clean_text(text):
    """Limpa e formata o texto extraído"""
    # Remove marcadores de página
    text = re.sub(r'=== PÁGINA \d+ ===\s*\n', '', text)
    
    # Remove linhas de copyright
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    
    # Remove números de página isolados no início
    text = re.sub(r'^\d+\s*\n', '', text, flags=re.MULTILINE)
    
    # Remove múltiplas linhas em branco
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Remove espaços em branco no início e fim
    text = text.strip()
    
    return text

def format_content_as_steps(text):
    """Formata o conteúdo identificando e organizando passos"""
    lines = text.split('\n')
    formatted = []
    current_step = None
    current_content = []
    
    for line in lines:
        line = line.strip()
        if not line:
            if current_content:
                formatted.append('\n'.join(current_content))
                current_content = []
            continue
        
        # Identifica início de passo (número seguido de ponto)
        step_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        if step_match:
            if current_step:
                formatted.append('\n'.join(current_content))
            current_step = step_match.group(1)
            current_content = [f"<strong>Passo {current_step}:</strong> {step_match.group(2)}"]
        else:
            current_content.append(line)
    
    if current_content:
        formatted.append('\n'.join(current_content))
    
    return formatted if formatted else [text]

def generate_html_content(title, content, images, pdf_name):
    """Gera conteúdo HTML para um documento"""
    html = f"""
    <div class="document-section">
        <h2 id="{pdf_name}">{title}</h2>
        <div class="content">
"""
    
    # Processa o conteúdo
    content = clean_text(content)
    content = translate_text(content)
    
    # Divide em parágrafos
    paragraphs = re.split(r'\n\s*\n', content)
    
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        # Identifica títulos (linhas curtas em maiúsculas ou começando com número)
        if re.match(r'^\d+\.\s+[A-Z]', para) and len(para) < 100:
            # É um título de seção
            title_text = re.sub(r'^\d+\.\s+', '', para)
            html += f'            <h3>{title_text}</h3>\n'
        # Identifica passos numerados
        elif re.match(r'^\d+\.\s+', para):
            step_match = re.match(r'^(\d+)\.\s+(.+)$', para, re.DOTALL)
            if step_match:
                step_num = step_match.group(1)
                step_content = step_match.group(2).strip()
                html += f'            <div class="step-box">\n'
                html += f'                <h4>Passo {step_num}</h4>\n'
                html += f'                <p>{step_content}</p>\n'
                html += f'            </div>\n'
            else:
                html += f'            <p>{para}</p>\n'
        # Identifica notas
        elif para.startswith('Note:') or para.startswith('Nota:'):
            note_content = re.sub(r'^(Note|Nota):\s*', '', para, flags=re.IGNORECASE)
            html += f'            <div class="note-box">\n'
            html += f'                <strong>Nota:</strong> {note_content}\n'
            html += f'            </div>\n'
        # Identifica avisos
        elif para.startswith('Warning:') or para.startswith('Aviso:'):
            warning_content = re.sub(r'^(Warning|Aviso):\s*', '', para, flags=re.IGNORECASE)
            html += f'            <div class="warning-box">\n'
            html += f'                <strong>Aviso:</strong> {warning_content}\n'
            html += f'            </div>\n'
        # Identifica listas
        elif re.match(r'^[\d•\-\*]\s+', para):
            html += '            <ul>\n'
            items = re.split(r'\n(?=[\d•\-\*]\s+)', para)
            for item in items:
                item = re.sub(r'^[\d•\-\*]\s+', '', item).strip()
                if item:
                    html += f'                <li>{item}</li>\n'
            html += '            </ul>\n'
        # Parágrafo normal
        else:
            html += f'            <p>{para}</p>\n'
    
    # Adiciona imagens no final da seção
    if images:
        html += '            <div class="images-gallery">\n'
        html += '                <h4>Imagens de Referência</h4>\n'
        for img_path in images[:10]:  # Limita a 10 imagens por seção para não sobrecarregar
            html += f'                <img src="{img_path}" alt="Imagem do guia" class="guide-image" loading="lazy" />\n'
        html += '            </div>\n'
    
    html += """
        </div>
    </div>
"""
    return html

def generate_main_html(documents_data):
    """Gera o arquivo HTML principal"""
    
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
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.8;
            color: #333;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: white;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            margin-top: 20px;
            margin-bottom: 20px;
        }}
        
        header {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            padding: 40px;
            margin: -20px -20px 30px -20px;
            border-radius: 5px 5px 0 0;
            text-align: center;
        }}
        
        header h1 {{
            font-size: 2.8em;
            margin-bottom: 15px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        
        header p {{
            font-size: 1.2em;
            opacity: 0.95;
            margin: 5px 0;
        }}
        
        .toc {{
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            padding: 25px;
            border-radius: 8px;
            margin-bottom: 40px;
            border-left: 5px solid #F80000;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        .toc h2 {{
            color: #F80000;
            margin-bottom: 20px;
            font-size: 1.8em;
        }}
        
        .toc ul {{
            list-style: none;
            columns: 2;
            column-gap: 20px;
        }}
        
        .toc li {{
            margin: 10px 0;
            break-inside: avoid;
        }}
        
        .toc a {{
            color: #333;
            text-decoration: none;
            padding: 8px 15px;
            display: block;
            border-radius: 5px;
            transition: all 0.3s;
            border-left: 3px solid transparent;
        }}
        
        .toc a:hover {{
            background-color: #fff;
            color: #F80000;
            border-left-color: #F80000;
            transform: translateX(5px);
        }}
        
        .document-section {{
            margin-bottom: 60px;
            padding: 40px;
            background-color: white;
            border-radius: 8px;
            box-shadow: 0 3px 15px rgba(0,0,0,0.1);
            border-top: 4px solid #F80000;
        }}
        
        .document-section h2 {{
            color: #F80000;
            border-bottom: 3px solid #F80000;
            padding-bottom: 15px;
            margin-bottom: 30px;
            font-size: 2.2em;
        }}
        
        .document-section h3 {{
            color: #FF6B35;
            margin-top: 35px;
            margin-bottom: 20px;
            font-size: 1.6em;
            border-left: 4px solid #FF6B35;
            padding-left: 15px;
        }}
        
        .document-section h4 {{
            color: #666;
            margin-top: 25px;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}
        
        .content p {{
            margin-bottom: 18px;
            text-align: justify;
            font-size: 1.05em;
        }}
        
        .content ul, .content ol {{
            margin: 20px 0;
            padding-left: 40px;
        }}
        
        .content li {{
            margin: 10px 0;
            line-height: 1.8;
        }}
        
        .images-gallery {{
            margin: 30px 0;
            text-align: center;
            padding: 20px;
            background-color: #f8f9fa;
            border-radius: 8px;
        }}
        
        .images-gallery h4 {{
            margin-bottom: 20px;
            color: #F80000;
        }}
        
        .guide-image {{
            max-width: 100%;
            height: auto;
            margin: 15px;
            border: 2px solid #ddd;
            border-radius: 8px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.15);
            transition: transform 0.3s;
        }}
        
        .guide-image:hover {{
            transform: scale(1.02);
            box-shadow: 0 6px 15px rgba(0,0,0,0.25);
        }}
        
        .step-box {{
            background: linear-gradient(135deg, #fff3cd 0%, #ffeaa7 100%);
            border-left: 5px solid #ffc107;
            padding: 20px;
            margin: 25px 0;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .step-box h4 {{
            color: #856404;
            margin-top: 0;
            margin-bottom: 15px;
            font-size: 1.4em;
        }}
        
        .note-box {{
            background: linear-gradient(135deg, #d1ecf1 0%, #bee5eb 100%);
            border-left: 5px solid #0c5460;
            padding: 20px;
            margin: 25px 0;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .note-box strong {{
            color: #0c5460;
        }}
        
        .warning-box {{
            background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
            border-left: 5px solid #dc3545;
            padding: 20px;
            margin: 25px 0;
            border-radius: 5px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }}
        
        .warning-box strong {{
            color: #721c24;
        }}
        
        footer {{
            text-align: center;
            padding: 30px;
            margin-top: 60px;
            border-top: 3px solid #eee;
            color: #666;
            background-color: #f8f9fa;
            border-radius: 0 0 8px 8px;
        }}
        
        @media print {{
            .toc {{
                page-break-after: always;
            }}
            .document-section {{
                page-break-inside: avoid;
            }}
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
                margin: 10px;
            }}
            
            header h1 {{
                font-size: 1.8em;
            }}
            
            .toc ul {{
                columns: 1;
            }}
            
            .document-section {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🚀 Programa Oracle Academy</h1>
            <p><strong>Material de Aula - Turmas TDS Agosto 2026</strong></p>
            <p>Início: Fevereiro 2026</p>
            <p style="font-size: 0.9em; margin-top: 15px; opacity: 0.9;">Gerado em: {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>
        </header>
        
        <div class="toc">
            <h2>📚 Índice de Conteúdo</h2>
            <ul>
"""
    
    # Adiciona links do índice
    for i, doc in enumerate(documents_data, 1):
        doc_id = doc['name'].replace(' ', '-').lower()
        html += f'                <li><a href="#{doc_id}">{i}. {doc["title"]}</a></li>\n'
    
    html += """            </ul>
        </div>
        
        <main>
"""
    
    # Adiciona conteúdo de cada documento
    for doc in documents_data:
        html += generate_html_content(doc['title'], doc['content'], doc['images'], doc['name'])
    
    html += """
        </main>
        
        <footer>
            <p><strong>Material desenvolvido para o Programa Oracle Academy - Turmas TDS 2026</strong></p>
            <p>Oracle Academy Cloud Program - Oracle Corporation</p>
            <p style="margin-top: 15px; font-size: 0.9em;">Este material foi criado para facilitar o ensino e aprendizado das tecnologias Oracle Cloud</p>
        </footer>
    </div>
</body>
</html>
"""
    
    return html

def main():
    """Função principal"""
    print("=" * 60)
    print("Gerador de Material HTML - Oracle Academy")
    print("=" * 60)
    print("\nGerando material HTML em português...\n")
    
    # Configurações
    extracted_dir = "material_extraido"
    images_dir = os.path.join(extracted_dir, "images")
    output_dir = "material_html"
    os.makedirs(output_dir, exist_ok=True)
    
    # Mapeamento de títulos em português
    titles_pt = {
        "1-APEX_Instructor_Guide": "1. Guia do Instrutor Oracle APEX",
        "2-APEX_Creating a simple Autonomous Database application in Oracle APEX": "2. Criando uma Aplicação Simples de Autonomous Database no Oracle APEX",
        "3-APEX_Transfer_Schema_Data_and_Applications_In_Apex": "3. Transferindo Schema, Dados e Aplicações no Oracle APEX",
        "4-APEX_Sharing_Autonomous_Database_Instance_with_Learners_Using_APEX": "4. Compartilhando Instância de Autonomous Database com Alunos Usando Oracle APEX",
        "5-Autonomous Database Startup Guide": "5. Guia de Inicialização do Autonomous Database",
        "6-SQL Developer Startup Guide": "6. Guia de Inicialização do SQL Developer",
        "7-Autonomous Database com AgentAI": "7. Autonomous Database com AgentAI"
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
            
            # Adiciona aos documentos
            title = titles_pt.get(pdf_name, pdf_name)
            documents_data.append({
                'name': pdf_name.replace(' ', '-').lower(),
                'title': title,
                'content': content,
                'images': images
            })
    
    # Adiciona conteúdo dos arquivos .md
    print("\n✓ Processando arquivos Markdown...")
    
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
    print("\n✓ Gerando arquivo HTML...")
    html_content = generate_main_html(documents_data)
    
    # Salva o arquivo HTML
    output_file = os.path.join(output_dir, "index.html")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Copia imagens para o diretório de saída
    print("✓ Copiando imagens...")
    import shutil
    output_images_dir = os.path.join(output_dir, "images")
    if os.path.exists(images_dir):
        if os.path.exists(output_images_dir):
            shutil.rmtree(output_images_dir)
        shutil.copytree(images_dir, output_images_dir)
    
    print("\n" + "=" * 60)
    print("✓ Material HTML gerado com sucesso!")
    print("=" * 60)
    print(f"\n📄 Arquivo principal: {output_file}")
    print(f"📚 Total de documentos: {len(documents_data)}")
    print(f"\n🌐 Abra o arquivo {output_file} no navegador para visualizar o material.")
    print("\n")

def get_image_paths(pdf_name, images_dir):
    """Obtém lista de imagens associadas a um PDF"""
    img_dir = os.path.join(images_dir, pdf_name)
    if not os.path.exists(img_dir):
        return []
    
    images = sorted([f for f in os.listdir(img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    return [os.path.join("images", pdf_name, img) for img in images]

if __name__ == "__main__":
    main()


