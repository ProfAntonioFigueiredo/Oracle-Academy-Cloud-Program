#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Processa todos os PDFs e gera guias HTML
Cria também um menu principal para navegação
"""

import os
import sys
from gerar_guia_pdf import process_pdf

# Lista de documentos na ordem especificada
DOCUMENTOS = [
    {
        'pdf': '0-GettingStartedwiththeOracleAcademyCloudProgram.md',
        'title': 'Getting Started with Oracle Academy Cloud Program',
        'folder': '00-getting-started',
        'skip': True  # É um .md, não PDF
    },
    {
        'pdf': '1-APEX_Instructor_Guide.pdf',
        'title': 'Guia do Instrutor Oracle APEX',
        'folder': '01-apex-instructor-guide'
    },
    {
        'pdf': '2-APEX_Creating a simple Autonomous Database application in Oracle APEX.pdf',
        'title': 'Criando Aplicação Simples no Oracle APEX',
        'folder': '02-apex-creating-app'
    },
    {
        'pdf': '3-APEX_Transfer_Schema_Data_and_Applications_In_Apex.pdf',
        'title': 'Transferindo Schema, Dados e Aplicações no APEX',
        'folder': '03-apex-transfer-schema'
    },
    {
        'pdf': '4-APEX_Sharing_Autonomous_Database_Instance_with_Learners_Using_APEX.pdf',
        'title': 'Compartilhando Autonomous Database com Alunos',
        'folder': '04-apex-sharing-db'
    },
    {
        'pdf': '5-Autonomous Database Startup Guide.pdf',
        'title': 'Guia de Inicialização do Autonomous Database',
        'folder': '05-autonomous-db-startup'
    },
    {
        'pdf': '6-SQL Developer Startup Guide.pdf',
        'title': 'Guia de Inicialização do SQL Developer',
        'folder': '06-sql-developer-startup'
    },
    {
        'pdf': '7-Autonomous Database com AgentAI.pdf',
        'title': 'Autonomous Database com AgentAI',
        'folder': '07-autonomous-db-agentai'
    },
    {
        'pdf': 'OCI Lab 1 Compute VM - Create Oracle Linux Server.pdf',
        'title': 'OCI Lab 1 - Criar Servidor Oracle Linux',
        'folder': '08-oci-lab-1-linux-server'
    },
    {
        'pdf': 'OCI Lab 2 Compute VM - Install Linux GUI and Java IDE.pdf',
        'title': 'OCI Lab 2 - Instalar GUI Linux e Java IDE',
        'folder': '09-oci-lab-2-gui-java'
    },
    {
        'pdf': 'OCI Lab 3 Compute VM - Provision an Ubuntu Linux Server.pdf',
        'title': 'OCI Lab 3 - Provisionar Servidor Ubuntu Linux',
        'folder': '10-oci-lab-3-ubuntu'
    },
    {
        'pdf': 'OCI Lab 4 Compute VM - Linux Command Line Language.pdf',
        'title': 'OCI Lab 4 - Linha de Comando Linux',
        'folder': '11-oci-lab-4-command-line'
    },
    {
        'pdf': 'OCI Lab 5 Compute VM - Oracle_Cloud_Compute_VM_Install_Apache_and_PHP.pdf',
        'title': 'OCI Lab 5 - Instalar Apache e PHP',
        'folder': '12-oci-lab-5-apache-php'
    },
]

def gerar_menu_principal(documentos_processados):
    """Gera o HTML do menu principal"""
    
    menu_items = ""
    for i, doc in enumerate(documentos_processados, 1):
        if doc.get('skip'):
            continue
        folder = doc['folder']
        title = doc['title']
        menu_items += f'''            <div class="doc-card" onclick="window.location.href='{folder}/index.html'">
                <div class="doc-number">{i:02d}</div>
                <div class="doc-content">
                    <h3>{title}</h3>
                    <p class="doc-folder">{folder}</p>
                </div>
                <div class="doc-arrow">→</div>
            </div>
'''
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Material Oracle Academy - TDS 2026</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 40px 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        .header {{
            text-align: center;
            color: white;
            margin-bottom: 50px;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        
        .header p {{
            font-size: 1.2em;
            opacity: 0.9;
        }}
        
        .docs-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }}
        
        .doc-card {{
            background: white;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.2);
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            gap: 20px;
            border-left: 5px solid #F80000;
        }}
        
        .doc-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 12px 35px rgba(0,0,0,0.3);
        }}
        
        .doc-number {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5em;
            font-weight: bold;
            flex-shrink: 0;
        }}
        
        .doc-content {{
            flex: 1;
        }}
        
        .doc-content h3 {{
            color: #2c3e50;
            margin-bottom: 8px;
            font-size: 1.2em;
        }}
        
        .doc-folder {{
            color: #7f8c8d;
            font-size: 0.9em;
            font-family: monospace;
        }}
        
        .doc-arrow {{
            font-size: 2em;
            color: #F80000;
            transition: transform 0.3s;
        }}
        
        .doc-card:hover .doc-arrow {{
            transform: translateX(5px);
        }}
        
        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 2em;
            }}
            
            .docs-grid {{
                grid-template-columns: 1fr;
            }}
            
            .doc-card {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📚 Material Oracle Academy</h1>
            <p>Programa TDS 2026 - Guias e Tutoriais</p>
        </div>
        
        <div class="docs-grid">
{menu_items}        </div>
    </div>
</body>
</html>"""
    
    output_file = os.path.join('material_html', 'index.html')
    os.makedirs('material_html', exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ Menu principal criado: {output_file}")

def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador de Guias PDF - Processamento Completo")
    print("=" * 70)
    
    documentos_processados = []
    base_dir = 'material_html'
    
    for doc in DOCUMENTOS:
        if doc.get('skip'):
            print(f"\n⏭️  Pulando: {doc['pdf']} (não é PDF)")
            documentos_processados.append(doc)
            continue
        
        pdf_path = doc['pdf']
        output_dir = os.path.join(base_dir, doc['folder'])
        doc_title = doc['title']
        
        sucesso = process_pdf(pdf_path, output_dir, doc_title)
        
        if sucesso:
            documentos_processados.append(doc)
        else:
            print(f"  ⚠️  Falhou ao processar {doc['pdf']}")
    
    # Gera menu principal
    print("\n" + "=" * 70)
    print("Gerando Menu Principal...")
    print("=" * 70)
    gerar_menu_principal(documentos_processados)
    
    print("\n" + "=" * 70)
    print("✅ Processamento Concluído!")
    print("=" * 70)
    print(f"\n📊 Resumo:")
    print(f"   • Documentos processados: {len([d for d in documentos_processados if not d.get('skip')])}")
    print(f"   • Menu principal: material_html/index.html")
    print(f"\n🌐 Abra material_html/index.html no navegador para começar!")

if __name__ == "__main__":
    main()

