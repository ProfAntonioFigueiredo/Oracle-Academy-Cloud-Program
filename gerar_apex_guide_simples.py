#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Simples do Guia APEX - Versão com PDF Original + Painel de Tradução
Solução alternativa: Mantém PDF original e adiciona painel de tradução ao lado
"""

import os
import re
from pypdf import PdfReader
from datetime import datetime

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False

def extract_toc_from_pdf(pdf_path):
    """Extrai índice do PDF"""
    reader = PdfReader(pdf_path)
    first_page = reader.pages[0]
    text = first_page.extract_text()
    
    toc = []
    lines = text.split('\n')
    
    for line in lines:
        match = re.match(r'(\d+)\.\s+(.+?)\s+\.{3,}\s+(\d+)', line)
        if match:
            toc.append({
                'num': match.group(1),
                'title': match.group(2).strip(),
                'page': int(match.group(3))
            })
    
    return toc

def render_pdf_pages(pdf_path, output_dir):
    """Renderiza páginas do PDF como imagens"""
    if not PYMUPDF_AVAILABLE:
        print("❌ PyMuPDF não disponível. Instale com: pip3 install PyMuPDF")
        return None
    
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    doc = fitz.open(pdf_path)
    total_pages = len(doc)
    image_paths = []
    
    try:
        for page_num in range(total_pages):
            page = doc[page_num]
            mat = fitz.Matrix(2.0, 2.0)  # Alta resolução
            pix = page.get_pixmap(matrix=mat)
            
            img_path = os.path.join(images_dir, f"page_{page_num+1:03d}.png")
            pix.save(img_path)
            image_paths.append(f"images/page_{page_num+1:03d}.png")
            print(f"  ✓ Página {page_num+1}/{total_pages} renderizada", end='\r')
            pix = None
    finally:
        doc.close()
    
    print(f"\n✓ {total_pages} páginas renderizadas")
    return image_paths

def generate_html_with_translation_panel(toc, image_paths, output_file):
    """Gera HTML com PDF original + painel de tradução"""
    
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
            background: #f5f5f5;
            overflow-x: hidden;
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
        
        .main-container {{
            margin-left: 300px;
            padding: 20px;
        }}
        
        .page-container {{
            display: flex;
            gap: 20px;
            margin-bottom: 30px;
            background: white;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        
        .page-image-section {{
            flex: 1;
            padding: 20px;
            background: #f8f9fa;
            text-align: center;
        }}
        
        .page-image-section h3 {{
            color: #F80000;
            margin-bottom: 15px;
            font-size: 1.2em;
        }}
        
        .page-image {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
            cursor: zoom-in;
        }}
        
        .translation-panel {{
            flex: 1;
            padding: 20px;
            background: white;
            border-left: 3px solid #F80000;
        }}
        
        .translation-panel h4 {{
            color: #F80000;
            margin-bottom: 15px;
            font-size: 1.1em;
            border-bottom: 2px solid #F80000;
            padding-bottom: 10px;
        }}
        
        .translation-content {{
            line-height: 1.8;
            color: #333;
        }}
        
        .translation-content p {{
            margin: 10px 0;
            text-align: justify;
        }}
        
        .translate-button {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 1em;
            margin: 15px 0;
            width: 100%;
            transition: transform 0.2s;
        }}
        
        .translate-button:hover {{
            transform: scale(1.02);
        }}
        
        .translate-button:active {{
            transform: scale(0.98);
        }}
        
        .translation-note {{
            background: #e7f3ff;
            border-left: 4px solid #2196F3;
            padding: 15px;
            margin: 15px 0;
            border-radius: 4px;
            font-size: 0.9em;
        }}
        
        .translation-note strong {{
            color: #1976D2;
        }}
        
        .translation-content .step {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 12px 15px;
            margin: 15px 0;
            border-radius: 4px;
        }}
        
        .translation-content .step strong {{
            color: #856404;
        }}
        
        .translation-content .note {{
            background: #d1ecf1;
            border-left: 4px solid #0c5460;
            padding: 12px 15px;
            margin: 15px 0;
            border-radius: 4px;
        }}
        
        .translation-content .note strong {{
            color: #0c5460;
        }}
        
        .zoom-overlay {{
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.9);
            z-index: 2000;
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
        
        .info-banner {{
            background: linear-gradient(135deg, #F80000 0%, #FF6B35 100%);
            color: white;
            padding: 15px 20px;
            margin: 20px 0;
            border-radius: 8px;
            text-align: center;
        }}
        
        .info-banner p {{
            margin: 5px 0;
        }}
        
        @media (max-width: 1024px) {{
            .page-container {{
                flex-direction: column;
            }}
            
            .translation-panel {{
                border-left: none;
                border-top: 3px solid #F80000;
            }}
        }}
        
        @media (max-width: 768px) {{
            .sidebar {{
                transform: translateX(-100%);
                transition: transform 0.3s;
            }}
            
            .sidebar.open {{
                transform: translateX(0);
            }}
            
            .main-container {{
                margin-left: 0;
                padding: 10px;
            }}
            
            .menu-toggle {{
                display: block;
            }}
        }}
    </style>
</head>
<body>
    <button class="menu-toggle" onclick="toggleMenu()">☰ Menu</button>
    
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
        html += f'                <li class="toc-item">\n'
        html += f'                    <a href="#page-{item["page"]}" onclick="setActive(this)">\n'
        html += f'                        <span>{item["num"]}. {item["title"]}</span>\n'
        html += f'                        <span class="toc-page">Pág. {item["page"]}</span>\n'
        html += f'                    </a>\n'
        html += f'                </li>\n'
    
    html += """            </ul>
        </div>
    </nav>
    
    <div class="main-container">
        <div class="info-banner">
            <p><strong>📖 Guia do Instrutor Oracle APEX</strong></p>
            <p>Visualize o PDF original à esquerda e a tradução em português à direita</p>
        </div>
"""
    
    # Adiciona cada página
    for i, img_path in enumerate(image_paths, 1):
        html += f'        <div class="page-container" id="page-{i}">\n'
        html += f'            <div class="page-image-section">\n'
        html += f'                <h3>📄 Página {i} - PDF Original</h3>\n'
        html += f'                <img src="{img_path}" alt="Página {i}" class="page-image" onclick="zoomImage(this)" />\n'
        html += f'            </div>\n'
        html += f'            <div class="translation-panel">\n'
        html += f'                <h4>🇧🇷 Tradução em Português</h4>\n'
        html += f'                <button class="translate-button" onclick="translatePage({i})">\n'
        html += f'                    🌐 Traduzir Página {i} com Google Translate\n'
        html += f'                </button>\n'
        html += f'                <div class="translation-note">\n'
        html += f'                    <strong>💡 Dica:</strong> Clique no botão acima para traduzir esta página automaticamente usando Google Translate. Ou use o PDF original à esquerda como referência.\n'
        html += f'                </div>\n'
        html += f'                <div class="translation-content" id="translation-{i}">\n'
        html += f'                    <p><em>Clique no botão "Traduzir" acima para ver o conteúdo em português.</em></p>\n'
        html += f'                </div>\n'
        html += f'            </div>\n'
        html += f'        </div>\n'
    
    html += """    </div>
    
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
        
        function setActive(element) {
            document.querySelectorAll('.toc-item a').forEach(a => {
                a.classList.remove('active');
            });
            element.classList.add('active');
            
            if (window.innerWidth <= 768) {
                document.getElementById('sidebar').classList.remove('open');
            }
        }
        
        function toggleMenu() {
            document.getElementById('sidebar').classList.toggle('open');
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
                }
            });
        });
        
        // Marca item ativo ao rolar
        window.addEventListener('scroll', () => {
            const sections = document.querySelectorAll('.page-container');
            const menuItems = document.querySelectorAll('.toc-item a');
            
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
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
    </script>
</body>
</html>
"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

def main():
    """Função principal"""
    print("=" * 70)
    print("Gerador Simples do Guia APEX - Versão com PDF + Tradução")
    print("=" * 70)
    print()
    
    pdf_path = "1-APEX_Instructor_Guide.pdf"
    if not os.path.exists(pdf_path):
        print(f"❌ Erro: Arquivo {pdf_path} não encontrado!")
        return
    
    output_dir = "material_html/apex_guide_simples"
    os.makedirs(output_dir, exist_ok=True)
    
    print("📄 Processando PDF...")
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    print(f"✓ PDF carregado: {total_pages} páginas\n")
    
    print("📑 Extraindo índice...")
    toc = extract_toc_from_pdf(pdf_path)
    print(f"✓ Índice extraído: {len(toc)} seções\n")
    
    print("🖼️  Renderizando páginas...")
    image_paths = render_pdf_pages(pdf_path, output_dir)
    
    if not image_paths:
        print("❌ Não foi possível renderizar as páginas!")
        return
    
    print("\n🎨 Gerando HTML...")
    output_file = os.path.join(output_dir, "index.html")
    generate_html_with_translation_panel(toc, image_paths, output_file)
    
    print("\n" + "=" * 70)
    print("✅ Guia APEX Simples gerado com sucesso!")
    print("=" * 70)
    print(f"\n📄 Arquivo: {output_file}")
    print(f"📚 Páginas: {total_pages}")
    print(f"🖼️  Imagens: {len(image_paths)}")
    print(f"\n🌐 Abra o arquivo no navegador!")
    print("   Esta versão mostra o PDF original + painel para tradução")
    print("   (Você pode adicionar traduções manualmente no painel)")

if __name__ == "__main__":
    main()

