#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador de Material HTML em Português para o Programa Oracle Academy
Converte PDFs extraídos em material HTML navegável com passo a passo
"""

import os
import re
from pathlib import Path
from datetime import datetime

# Mapeamento de traduções comuns
TRANSLATIONS = {
    "Step": "Passo",
    "Steps": "Passos",
    "Introduction": "Introdução",
    "Contents": "Conteúdo",
    "Page": "Página",
    "Note": "Nota",
    "Warning": "Aviso",
    "Important": "Importante",
    "Click": "Clique",
    "Select": "Selecione",
    "Enter": "Digite",
    "Create": "Criar",
    "Sign in": "Entrar",
    "Sign out": "Sair",
    "Database": "Banco de Dados",
    "Account": "Conta",
    "Password": "Senha",
    "Username": "Nome de usuário",
    "Guide": "Guia",
    "Instructor": "Instrutor",
    "Learner": "Aprendiz",
    "Student": "Aluno",
}

def translate_common_terms(text):
    """Traduz termos comuns do inglês para português"""
    for en, pt in TRANSLATIONS.items():
        # Substitui palavras inteiras
        text = re.sub(r'\b' + en + r'\b', pt, text, flags=re.IGNORECASE)
    return text

def clean_text(text):
    """Limpa e formata o texto extraído"""
    # Remove múltiplas linhas em branco
    text = re.sub(r'\n{3,}', '\n\n', text)
    # Remove linhas de copyright repetitivas
    text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
    # Remove números de página isolados
    text = re.sub(r'^=== PÁGINA \d+ ===\s*\n', '', text, flags=re.MULTILINE)
    return text.strip()

def extract_steps(text):
    """Extrai passos numerados do texto"""
    steps = []
    # Padrões para identificar passos
    patterns = [
        r'(\d+\.\s+[^\n]+(?:\n(?!\d+\.)[^\n]+)*)',  # 1. Passo...
        r'(Step \d+[^\n]+(?:\n(?!Step \d+)[^\n]+)*)',  # Step 1...
        r'(Passo \d+[^\n]+(?:\n(?!Passo \d+)[^\n]+)*)',  # Passo 1...
    ]
    
    for pattern in patterns:
        matches = re.finditer(pattern, text, re.MULTILINE | re.IGNORECASE)
        for match in matches:
            step_text = match.group(1).strip()
            if len(step_text) > 10:  # Ignora passos muito curtos
                steps.append(step_text)
    
    return steps if steps else [text]  # Se não encontrar passos, retorna o texto completo

def get_image_paths(pdf_name, images_dir):
    """Obtém lista de imagens associadas a um PDF"""
    img_dir = os.path.join(images_dir, pdf_name)
    if not os.path.exists(img_dir):
        return []
    
    images = sorted([f for f in os.listdir(img_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    return [os.path.join("images", pdf_name, img) for img in images]

def generate_html_content(title, content, images, pdf_name):
    """Gera conteúdo HTML para um documento"""
    html = f"""
    <div class="document-section">
        <h2 id="{pdf_name}">{title}</h2>
        <div class="content">
"""
    
    # Adiciona imagens se houver
    if images:
        html += '            <div class="images-gallery">\n'
        for img_path in images:
            html += f'                <img src="{img_path}" alt="Imagem do guia" class="guide-image" />\n'
        html += '            </div>\n'
    
    # Processa o conteúdo
    paragraphs = content.split('\n\n')
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        # Identifica títulos
        if re.match(r'^#{1,3}\s+', para) or re.match(r'^\d+\.\s+[A-Z]', para):
            if para.startswith('#'):
                level = len(para) - len(para.lstrip('#'))
                title_text = para.lstrip('#').strip()
                html += f'            <h{min(level+2, 6)}>{title_text}</h{min(level+2, 6)}>\n'
            else:
                html += f'            <h3>{para}</h3>\n'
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
            para = translate_common_terms(para)
            html += f'            <p>{para}</p>\n'
    
    html += """
        </div>
    </div>
"""
    return html

def generate_main_html(documents_data):
    """Gera o arquivo HTML principal"""
    
    # Cabeçalho HTML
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
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: white;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        
        header {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            padding: 30px;
            margin: -20px -20px 30px -20px;
            border-radius: 5px 5px 0 0;
        }}
        
        header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .toc {{
            background-color: #f8f9fa;
            padding: 20px;
            border-radius: 5px;
            margin-bottom: 30px;
            border-left: 4px solid #F80000;
        }}
        
        .toc h2 {{
            color: #F80000;
            margin-bottom: 15px;
        }}
        
        .toc ul {{
            list-style: none;
        }}
        
        .toc li {{
            margin: 8px 0;
        }}
        
        .toc a {{
            color: #333;
            text-decoration: none;
            padding: 5px 10px;
            display: block;
            border-radius: 3px;
            transition: background-color 0.3s;
        }}
        
        .toc a:hover {{
            background-color: #e9ecef;
            color: #F80000;
        }}
        
        .document-section {{
            margin-bottom: 50px;
            padding: 30px;
            background-color: white;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
        
        .document-section h2 {{
            color: #F80000;
            border-bottom: 3px solid #F80000;
            padding-bottom: 10px;
            margin-bottom: 20px;
            font-size: 2em;
        }}
        
        .document-section h3 {{
            color: #FF6B35;
            margin-top: 25px;
            margin-bottom: 15px;
            font-size: 1.5em;
        }}
        
        .document-section h4 {{
            color: #666;
            margin-top: 20px;
            margin-bottom: 10px;
        }}
        
        .content p {{
            margin-bottom: 15px;
            text-align: justify;
        }}
        
        .content ul, .content ol {{
            margin: 15px 0;
            padding-left: 30px;
        }}
        
        .content li {{
            margin: 8px 0;
        }}
        
        .images-gallery {{
            margin: 20px 0;
            text-align: center;
        }}
        
        .guide-image {{
            max-width: 100%;
            height: auto;
            margin: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
        
        .step-box {{
            background-color: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 20px 0;
            border-radius: 3px;
        }}
        
        .note-box {{
            background-color: #d1ecf1;
            border-left: 4px solid #0c5460;
            padding: 15px;
            margin: 20px 0;
            border-radius: 3px;
        }}
        
        .warning-box {{
            background-color: #f8d7da;
            border-left: 4px solid #dc3545;
            padding: 15px;
            margin: 20px 0;
            border-radius: 3px;
        }}
        
        footer {{
            text-align: center;
            padding: 20px;
            margin-top: 50px;
            border-top: 2px solid #eee;
            color: #666;
        }}
        
        @media print {{
            .toc {{
                page-break-after: always;
            }}
        }}
        
        @media (max-width: 768px) {{
            .container {{
                padding: 10px;
            }}
            
            header h1 {{
                font-size: 1.8em;
            }}
            
            .document-section {{
                padding: 15px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Programa Oracle Academy</h1>
            <p>Material de Aula - Turmas TDS Agosto 2026 | Início: Fevereiro 2026</p>
            <p style="font-size: 0.9em; margin-top: 10px;">Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}</p>
        </header>
        
        <div class="toc">
            <h2>Índice de Conteúdo</h2>
            <ul>
"""
    
    # Adiciona links do índice
    for doc in documents_data:
        doc_id = doc['name'].replace(' ', '-').lower()
        html += f'                <li><a href="#{doc_id}">{doc["title"]}</a></li>\n'
    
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
            <p>Material desenvolvido para o Programa Oracle Academy - Turmas TDS 2026</p>
            <p>Oracle Academy Cloud Program - Oracle Corporation</p>
        </footer>
    </div>
</body>
</html>
"""
    
    return html

def main():
    """Função principal"""
    print("Gerando material HTML em português...")
    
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
            print(f"Processando: {pdf_name}")
            
            # Lê o conteúdo
            with open(text_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Limpa o conteúdo
            content = clean_text(content)
            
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
    print("Processando arquivos Markdown...")
    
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
    
    # Gera HTML principal
    print("Gerando arquivo HTML...")
    html_content = generate_main_html(documents_data)
    
    # Salva o arquivo HTML
    output_file = os.path.join(output_dir, "index.html")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    # Copia imagens para o diretório de saída
    print("Copiando imagens...")
    import shutil
    output_images_dir = os.path.join(output_dir, "images")
    if os.path.exists(images_dir):
        if os.path.exists(output_images_dir):
            shutil.rmtree(output_images_dir)
        shutil.copytree(images_dir, output_images_dir)
    
    print(f"\n✓ Material HTML gerado com sucesso!")
    print(f"✓ Arquivo principal: {output_file}")
    print(f"✓ Total de documentos: {len(documents_data)}")
    print(f"\nAbra o arquivo {output_file} no navegador para visualizar o material.")

if __name__ == "__main__":
    main()


