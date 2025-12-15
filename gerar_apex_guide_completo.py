#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Completo do Guia APEX - Renderiza PDF como Imagens
Preserva layout original e evita quebra de imagens
"""

import os
import re
from pypdf import PdfReader
from pathlib import Path
from datetime import datetime

try:
    from pdf2image import convert_from_path
    PDF2IMAGE_AVAILABLE = True
except ImportError:
    PDF2IMAGE_AVAILABLE = False
    print("⚠️  pdf2image não disponível. Tentando método alternativo...")

def extract_toc_from_pdf(pdf_path):
    """Extrai índice do PDF"""
    reader = PdfReader(pdf_path)
    first_page = reader.pages[0]
    text = first_page.extract_text()
    
    toc = []
    lines = text.split('\n')
    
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

def extract_text_from_pages(pdf_path):
    """Extrai texto de cada página para tradução"""
    reader = PdfReader(pdf_path)
    pages_text = []
    
    for page_num, page in enumerate(reader.pages, 1):
        text = page.extract_text()
        # Remove copyright
        text = re.sub(r'Copyright ©.*?Other names may be trademarks.*?\n', '', text, flags=re.DOTALL)
        pages_text.append({
            'page': page_num,
            'text': text
        })
    
    return pages_text

def translate_text(text):
    """Traduz texto completo para português brasileiro mantendo estrutura"""
    try:
        from traducao_completa import translate_complete_text
        return translate_complete_text(text)
    except ImportError:
        # Fallback para tradução básica se módulo não estiver disponível
        return translate_text_basic(text)

def translate_text_basic(text):
    """Traduz texto básico (fallback)"""
    # Remove marcadores
    text = re.sub(r'=== PÁGINA \d+ ===\s*\n', '', text)
    text = re.sub(r'^\d+\s*$', '', text, flags=re.MULTILINE)
    
    # Traduções principais
    translations = {
        r'Requesting Oracle Academy Cloud Program Oracle APEX accounts':
            'Solicitando Contas Oracle APEX do Oracle Academy Cloud Program',
        r'First Time Logging in to Oracle APEX – on an Autonomous Database':
            'Primeira Vez Entrando no Oracle APEX – em um Autonomous Database',
        r'Changing your Oracle APEX Cloud Password':
            'Alterando sua Senha do Oracle APEX Cloud',
        r'Unlocking/Locking your Oracle APEX Cloud Account':
            'Desbloqueando/Bloqueando sua Conta Oracle APEX Cloud',
        r'Viewing Learner Schemas on Cloud':
            'Visualizando Esquemas de Alunos na Nuvem',
        r'Browsing Learner Database Objects on Cloud':
            'Navegando Objetos de Banco de Dados de Alunos na Nuvem',
        r'Checking Homework Assignments from the Script Repository on Cloud':
            'Verificando Tarefas de Casa do Repositório de Scripts na Nuvem',
        r'Disable Auto-Commit':
            'Desabilitar Auto-Commit',
        r'Sharing your Autonomous Database Instance with Learners':
            'Compartilhando sua Instância de Autonomous Database com Alunos',
        r'How to add tables and data to APEX accounts':
            'Como adicionar tabelas e dados a contas APEX',
        r'Sign into your Oracle Cloud Account':
            'Entre em sua Conta Oracle Cloud',
        r'Click the Navigation Menu \(top left\), select Oracle Database and Autonomous Database':
            'Clique no Menu de Navegação (canto superior esquerdo), selecione Oracle Database e Autonomous Database',
        r'Click <Your Database> from the list':
            'Clique em <Seu Banco de Dados> da lista',
        r'Click Database actions, View all database actions':
            'Clique em Database actions, Ver todas as ações do banco de dados',
        r'Select APEX under the Development section':
            'Selecione APEX na seção Desenvolvimento',
        r'Sign into Administration Services':
            'Entre nos Serviços de Administração',
        r'using the password supplied for administrator credentials':
            'usando a senha fornecida para credenciais de administrador',
        r'when creating your Autonomous Database instance':
            'ao criar sua instância do Autonomous Database',
        r'click Sign In to Administration':
            'clique em Entrar na Administração',
        r'Given this is your first-time entering APEX, click Create Workspace':
            'Como esta é sua primeira vez entrando no APEX, clique em Criar Espaço de Trabalho',
        r'Select New Schema':
            'Selecione Novo Esquema',
        r'For Workspace Name enter an appropriate name':
            'Para o Nome do Espaço de Trabalho, digite um nome apropriado',
        r'Enter a password to be used for APEX':
            'Digite uma senha para ser usada no APEX',
        r'\(follow Oracle password guidelines shown here\)':
            '(siga as diretrizes de senha da Oracle mostradas aqui)',
        r'\(Note:  It is recommended this remain the same as your ADMIN password\)':
            '(Nota: É recomendado que esta seja a mesma que sua senha ADMIN)',
        r'Click Create Workspace':
            'Clique em Criar Espaço de Trabalho',
        r'Click on the link within the success message':
            'Clique no link dentro da mensagem de sucesso',
        r'If you miss the above link then to switch, click your admin account at the top right and select Log Out':
            'Se você perder o link acima, então para alternar, clique em sua conta de administrador no canto superior direito e selecione Sair',
        r'Sign into your new Workspace using credentials established in step \d+':
            'Entre em seu novo Espaço de Trabalho usando as credenciais estabelecidas no passo anterior',
        r'You will see your workspace at the top right\.  Begin using APEX!':
            'Você verá seu espaço de trabalho no canto superior direito. Comece a usar o APEX!',
    }
    
    for pattern, replacement in translations.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE | re.MULTILINE)
    
    return text

def render_pdf_pages_as_images(pdf_path, output_dir):
    """Renderiza cada página do PDF como imagem"""
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    if PDF2IMAGE_AVAILABLE:
        try:
            print("📸 Renderizando PDF como imagens (alta qualidade)...")
            images = convert_from_path(pdf_path, dpi=200, fmt='png')
            
            image_paths = []
            for i, image in enumerate(images, 1):
                img_path = os.path.join(images_dir, f"page_{i:03d}.png")
                image.save(img_path, 'PNG', optimize=True)
                image_paths.append(f"images/page_{i:03d}.png")
                print(f"  ✓ Página {i}/{len(images)} renderizada", end='\r')
            
            print(f"\n✓ {len(images)} páginas renderizadas como imagens")
            return image_paths
        except Exception as e:
            print(f"⚠️  Erro ao usar pdf2image: {e}")
            print("   Tentando método alternativo...")
    
    # Método alternativo: usar PyMuPDF (fitz) se disponível
    try:
        import fitz  # PyMuPDF
        print("📸 Renderizando PDF usando PyMuPDF...")
        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        image_paths = []
        
        try:
            for page_num in range(total_pages):
                page = doc[page_num]
                # Renderiza em alta resolução
                mat = fitz.Matrix(2.0, 2.0)  # 2x zoom para melhor qualidade
                pix = page.get_pixmap(matrix=mat)
                
                img_path = os.path.join(images_dir, f"page_{page_num+1:03d}.png")
                pix.save(img_path)
                image_paths.append(f"images/page_{page_num+1:03d}.png")
                print(f"  ✓ Página {page_num+1}/{total_pages} renderizada", end='\r')
                pix = None  # Libera memória
        finally:
            doc.close()
        
        print(f"\n✓ {total_pages} páginas renderizadas como imagens")
        return image_paths
    except ImportError:
        print("❌ PyMuPDF não disponível. Instalando...")
        return None
    except Exception as e:
        print(f"⚠️  Erro: {e}")
        return None

def generate_html_with_full_pages(toc, pages_text, image_paths, output_file):
    """Gera HTML com páginas completas como imagens"""
    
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
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }}
        
        .menu-toggle {{
            display: none;
            position: fixed;
            top: 20px;
            left: 20px;
            z-index: 1001;
            background: #F80000;
            color: white;
            border: none;
            padding: 10px 15px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 1.2em;
        }}
        
        .sidebar {{
            position: fixed;
            left: 0;
            top: 0;
            width: 300px;
            height: 100vh;
            background: #2c3e50;
            color: white;
            overflow-y: auto;
            z-index: 1000;
            box-shadow: 2px 0 10px rgba(0,0,0,0.2);
        }}
        
        .sidebar::-webkit-scrollbar {{
            width: 8px;
        }}
        
        .sidebar::-webkit-scrollbar-track {{
            background: #34495e;
        }}
        
        .sidebar::-webkit-scrollbar-thumb {{
            background: #F80000;
            border-radius: 4px;
        }}
        
        .sidebar-header {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            padding: 25px 20px;
            text-align: center;
        }}
        
        .sidebar-header h1 {{
            font-size: 1.3em;
            margin-bottom: 5px;
        }}
        
        .sidebar-header p {{
            font-size: 0.85em;
            opacity: 0.9;
        }}
        
        .toc {{
            padding: 20px;
        }}
        
        .toc h2 {{
            color: #ecf0f1;
            margin-bottom: 20px;
            font-size: 1.2em;
            text-transform: uppercase;
            letter-spacing: 1px;
            border-bottom: 2px solid #F80000;
            padding-bottom: 10px;
        }}
        
        .toc-list {{
            list-style: none;
        }}
        
        .toc-item {{
            margin: 5px 0;
        }}
        
        .toc-item a {{
            color: #ecf0f1;
            text-decoration: none;
            display: block;
            padding: 12px 15px;
            border-radius: 4px;
            transition: all 0.3s;
            border-left: 3px solid transparent;
            font-size: 0.9em;
        }}
        
        .toc-item a:hover {{
            background: #34495e;
            color: #FF6B35;
            border-left-color: #FF6B35;
        }}
        
        .toc-item a.active {{
            background: #F80000;
            color: white;
            border-left-color: #FF6B35;
        }}
        
        .toc-page {{
            color: #95a5a6;
            font-size: 0.85em;
            float: right;
        }}
        
        .content {{
            margin-left: 300px;
            padding: 40px;
        }}
        
        @media (max-width: 768px) {{
            .sidebar {{
                transform: translateX(-100%);
                transition: transform 0.3s;
            }}
            
            .sidebar.open {{
                transform: translateX(0);
            }}
            
            .content {{
                margin-left: 0;
                padding: 20px;
            }}
            
            .menu-toggle {{
                display: block;
            }}
        }}
        
        .pdf-page {{
            margin-bottom: 50px;
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        .page-header {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            padding: 15px 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        
        .page-number {{
            font-weight: bold;
            font-size: 1.1em;
        }}
        
        .page-image-container {{
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
        }}
        
        .page-image {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            cursor: zoom-in;
            transition: transform 0.3s;
        }}
        
        .page-image:hover {{
            transform: scale(1.02);
        }}
        
        .page-text {{
            padding: 20px;
            background: white;
        }}
        
        .page-text h3 {{
            color: #F80000;
            margin: 25px 0 15px 0;
            font-size: 1.4em;
            border-left: 4px solid #F80000;
            padding-left: 15px;
        }}
        
        .page-text p {{
            margin: 10px 0;
            text-align: justify;
            line-height: 1.8;
        }}
        
        .step-box {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px 20px;
            margin: 15px 0;
            border-radius: 4px;
        }}
        
        .step-box strong {{
            color: #856404;
            display: block;
            margin-bottom: 8px;
        }}
        
        .zoom-overlay {{
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.9);
            z-index: 1000;
            cursor: zoom-out;
        }}
        
        .zoom-overlay.active {{
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        
        .zoom-image {{
            max-width: 90%;
            max-height: 90%;
            border-radius: 8px;
        }}
        
        @media print {{
            .toc {{
                position: relative;
            }}
            .pdf-page {{
                page-break-after: always;
            }}
        }}
        
        @media (max-width: 768px) {{
            .toc-list {{
                columns: 1;
            }}
            .content {{
                padding: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <nav class="sidebar" id="sidebar">
            <div class="sidebar-header">
                <h1>📚 Guia Oracle APEX</h1>
                <p>Oracle Academy</p>
            </div>
            <div class="toc">
                <h2>📑 Índice</h2>
                <ul class="toc-list">
"""
    
    # Adiciona índice
    for item in toc:
        # Traduz título do índice
        title_pt = translate_text(item["title"])
        html += f'                <li class="toc-item">\n'
        html += f'                    <a href="#page-{item["page"]}" onclick="setActive(this)">\n'
        html += f'                        <span>{item["num"]}. {title_pt}</span>\n'
        html += f'                        <span class="toc-page">Pág. {item["page"]}</span>\n'
        html += f'                    </a>\n'
        html += f'                </li>\n'
    
    html += """                </ul>
            </div>
        </nav>
        
        <button class="menu-toggle" onclick="toggleMenu()">☰ Menu</button>
        
        <div class="content">
"""
    
    # Adiciona cada página
    for i, page_text in enumerate(pages_text, 1):
        page_num = page_text['page']
        text = translate_text(page_text['text'])
        
        # Encontra imagem correspondente
        img_path = None
        if i <= len(image_paths):
            img_path = image_paths[i-1]
        
        html += f'            <div class="pdf-page" id="page-{page_num}">\n'
        html += f'                <div class="page-header">\n'
        html += f'                    <span class="page-number">📄 Página {page_num}</span>\n'
        html += f'                </div>\n'
        
        if img_path:
            html += f'                <div class="page-image-container">\n'
            html += f'                    <img src="{img_path}" alt="Página {page_num}" class="page-image" onclick="zoomImage(this)" />\n'
            html += f'                </div>\n'
        
        # Texto removido - apenas imagens são exibidas
        html += '            </div>\n'
    
    html += """        </div>
    </div>
    
    <div class="zoom-overlay" id="zoomOverlay" onclick="closeZoom()">
        <img src="" alt="Imagem ampliada" class="zoom-image" id="zoomImage" />
    </div>
    
    <script>
        function zoomImage(img) {
            const overlay = document.getElementById('zoomOverlay');
            const zoomImg = document.getElementById('zoomImage');
            zoomImg.src = img.src;
            overlay.classList.add('active');
        }
        
        function closeZoom() {
            document.getElementById('zoomOverlay').classList.remove('active');
        }
        
        function toggleMenu() {
            const sidebar = document.getElementById('sidebar');
            sidebar.classList.toggle('open');
        }
        
        function setActive(element) {
            // Remove active de todos os links
            document.querySelectorAll('.toc-item a').forEach(link => {
                link.classList.remove('active');
            });
            // Adiciona active ao link clicado
            element.classList.add('active');
        }
        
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
                    // Atualiza link ativo após scroll
                    setTimeout(() => setActive(this), 100);
                }
            });
        });
        
        // Atualiza link ativo ao fazer scroll
        window.addEventListener('scroll', function() {
            const sections = document.querySelectorAll('.pdf-page');
            const tocLinks = document.querySelectorAll('.toc-item a');
            
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.pageYOffset >= sectionTop - 200) {
                    current = section.getAttribute('id');
                }
            });
            
            tocLinks.forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === '#' + current) {
                    link.classList.add('active');
                }
            });
        });
        
        // Fecha menu ao clicar fora (mobile)
        document.addEventListener('click', function(event) {
            const sidebar = document.getElementById('sidebar');
            const menuToggle = document.querySelector('.menu-toggle');
            const isClickInsideSidebar = sidebar.contains(event.target);
            const isClickOnToggle = menuToggle && menuToggle.contains(event.target);
            
            if (!isClickInsideSidebar && !isClickOnToggle && window.innerWidth <= 768) {
                sidebar.classList.remove('open');
            }
        });
    </script>
</body>
</html>
"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador Completo do Guia APEX - Renderização de Páginas Completas")
    print("=" * 70)
    print()
    
    pdf_path = "1-APEX_Instructor_Guide.pdf"
    if not os.path.exists(pdf_path):
        print(f"❌ Erro: Arquivo {pdf_path} não encontrado!")
        return
    
    output_dir = "material_html/apex_guide_completo"
    os.makedirs(output_dir, exist_ok=True)
    
    print("📄 Processando PDF...")
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"✓ PDF carregado: {total_pages} páginas\n")
    
    # Extrai índice
    print("📑 Extraindo índice...")
    toc = extract_toc_from_pdf(pdf_path)
    print(f"✓ Índice extraído: {len(toc)} seções\n")
    
    # Extrai texto de cada página
    print("📝 Extraindo texto das páginas...")
    pages_text = extract_text_from_pages(pdf_path)
    print(f"✓ Texto extraído de {len(pages_text)} páginas\n")
    
    # Renderiza páginas como imagens
    print("🖼️  Renderizando páginas como imagens...")
    image_paths = render_pdf_pages_as_images(pdf_path, output_dir)
    
    if not image_paths:
        print("\n❌ Não foi possível renderizar as páginas como imagens.")
        print("   Instale uma das opções:")
        print("   1. pdf2image: pip3 install pdf2image (requer poppler)")
        print("   2. PyMuPDF: pip3 install PyMuPDF")
        return
    
    # Gera HTML
    print("\n🎨 Gerando HTML...")
    output_file = os.path.join(output_dir, "index.html")
    generate_html_with_full_pages(toc, pages_text, image_paths, output_file)
    
    print("\n" + "=" * 70)
    print("✅ Guia APEX Completo gerado com sucesso!")
    print("=" * 70)
    print(f"\n📄 Arquivo: {output_file}")
    print(f"📚 Páginas: {total_pages}")
    print(f"🖼️  Imagens: {len(image_paths)}")
    print(f"\n🌐 Abra o arquivo no navegador para visualizar!")
    print("   As páginas estão renderizadas como imagens completas,")
    print("   preservando o layout original do PDF!")

if __name__ == "__main__":
    main()

