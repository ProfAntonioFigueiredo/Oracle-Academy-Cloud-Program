#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador Genérico de Guias PDF - Renderiza PDF como Imagens
Cria HTML com menu lateral e apenas imagens (sem texto)
"""

import os
import re
from pypdf import PdfReader
from pathlib import Path

try:
    from pdf2image import convert_from_path
    PDF2IMAGE_AVAILABLE = True
except ImportError:
    PDF2IMAGE_AVAILABLE = False

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False

def extract_toc_from_pdf(pdf_path):
    """Extrai índice do PDF (se houver)"""
    try:
        reader = PdfReader(pdf_path)
        if len(reader.pages) == 0:
            return []
        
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
    except:
        return []

def render_pdf_pages_as_images(pdf_path, output_dir):
    """Renderiza cada página do PDF como imagem"""
    images_dir = os.path.join(output_dir, "images")
    os.makedirs(images_dir, exist_ok=True)
    
    if PDF2IMAGE_AVAILABLE:
        try:
            print("  📸 Renderizando com pdf2image...")
            images = convert_from_path(pdf_path, dpi=200, fmt='png')
            
            image_paths = []
            for i, image in enumerate(images, 1):
                img_path = os.path.join(images_dir, f"page_{i:03d}.png")
                image.save(img_path, 'PNG', optimize=True)
                image_paths.append(f"images/page_{i:03d}.png")
                print(f"    ✓ Página {i}/{len(images)}", end='\r')
            
            print(f"\n  ✓ {len(images)} páginas renderizadas")
            return image_paths
        except Exception as e:
            print(f"  ⚠️  Erro com pdf2image: {e}")
    
    if PYMUPDF_AVAILABLE:
        try:
            print("  📸 Renderizando com PyMuPDF...")
            doc = fitz.open(pdf_path)
            total_pages = len(doc)
            image_paths = []
            
            try:
                for page_num in range(total_pages):
                    page = doc[page_num]
                    mat = fitz.Matrix(2.0, 2.0)  # 2x zoom
                    pix = page.get_pixmap(matrix=mat)
                    
                    img_path = os.path.join(images_dir, f"page_{page_num+1:03d}.png")
                    pix.save(img_path)
                    image_paths.append(f"images/page_{page_num+1:03d}.png")
                    print(f"    ✓ Página {page_num+1}/{total_pages}", end='\r')
                    pix = None
            finally:
                doc.close()
            
            print(f"\n  ✓ {total_pages} páginas renderizadas")
            return image_paths
        except Exception as e:
            print(f"  ⚠️  Erro com PyMuPDF: {e}")
    
    return None

def generate_html(pdf_name, toc, image_paths, output_file, doc_title):
    """Gera HTML com menu lateral e imagens"""
    
    # Gera menu do índice
    toc_html = ""
    if toc:
        for item in toc:
            toc_html += f'                <li class="toc-item">\n'
            toc_html += f'                    <a href="#page-{item["page"]}" onclick="setActive(this)">\n'
            toc_html += f'                        <span>{item["num"]}. {item["title"]}</span>\n'
            toc_html += f'                        <span class="toc-page">Pág. {item["page"]}</span>\n'
            toc_html += f'                    </a>\n'
            toc_html += f'                </li>\n'
    else:
        # Se não houver índice, cria links para cada página
        for i in range(1, len(image_paths) + 1):
            toc_html += f'                <li class="toc-item">\n'
            toc_html += f'                    <a href="#page-{i}" onclick="setActive(this)">\n'
            toc_html += f'                        <span>Página {i}</span>\n'
            toc_html += f'                        <span class="toc-page">Pág. {i}</span>\n'
            toc_html += f'                    </a>\n'
            toc_html += f'                </li>\n'
    
    # Gera páginas
    pages_html = ""
    for i, img_path in enumerate(image_paths, 1):
        pages_html += f'            <div class="pdf-page" id="page-{i}">\n'
        pages_html += f'                <div class="page-header">\n'
        pages_html += f'                    <span class="page-number">📄 Página {i}</span>\n'
        pages_html += f'                </div>\n'
        pages_html += f'                <div class="page-image-container">\n'
        pages_html += f'                    <img src="{img_path}" alt="Página {i}" class="page-image" onclick="zoomImage(this)" />\n'
        pages_html += f'                </div>\n'
        pages_html += f'            </div>\n'
    
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{doc_title} - Oracle Academy</title>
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
    </style>
</head>
<body>
    <div class="container">
        <nav class="sidebar" id="sidebar">
            <div class="sidebar-header">
                <h1>📚 {doc_title}</h1>
                <p>Oracle Academy</p>
            </div>
            <div class="toc">
                <h2>📑 Índice</h2>
                <ul class="toc-list">
{toc_html}                </ul>
            </div>
        </nav>
        
        <button class="menu-toggle" onclick="toggleMenu()">☰ Menu</button>
        
        <div class="content">
{pages_html}        </div>
    </div>
    
    <div class="zoom-overlay" id="zoomOverlay" onclick="closeZoom()">
        <img src="" alt="Imagem ampliada" class="zoom-image" id="zoomImage" />
    </div>
    
    <script>
        function zoomImage(img) {{
            const overlay = document.getElementById('zoomOverlay');
            const zoomImg = document.getElementById('zoomImage');
            zoomImg.src = img.src;
            overlay.classList.add('active');
        }}
        
        function closeZoom() {{
            document.getElementById('zoomOverlay').classList.remove('active');
        }}
        
        function toggleMenu() {{
            const sidebar = document.getElementById('sidebar');
            sidebar.classList.toggle('open');
        }}
        
        function setActive(element) {{
            document.querySelectorAll('.toc-item a').forEach(link => {{
                link.classList.remove('active');
            }});
            element.classList.add('active');
        }}
        
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {{
            anchor.addEventListener('click', function (e) {{
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {{
                    target.scrollIntoView({{
                        behavior: 'smooth',
                        block: 'start'
                    }});
                    setTimeout(() => setActive(this), 100);
                }}
            }});
        }});
        
        window.addEventListener('scroll', function() {{
            const sections = document.querySelectorAll('.pdf-page');
            const tocLinks = document.querySelectorAll('.toc-item a');
            
            let current = '';
            sections.forEach(section => {{
                const sectionTop = section.offsetTop;
                if (window.pageYOffset >= sectionTop - 200) {{
                    current = section.getAttribute('id');
                }}
            }});
            
            tocLinks.forEach(link => {{
                link.classList.remove('active');
                if (link.getAttribute('href') === '#' + current) {{
                    link.classList.add('active');
                }}
            }});
        }});
        
        document.addEventListener('click', function(event) {{
            const sidebar = document.getElementById('sidebar');
            const menuToggle = document.querySelector('.menu-toggle');
            const isClickInsideSidebar = sidebar.contains(event.target);
            const isClickOnToggle = menuToggle && menuToggle.contains(event.target);
            
            if (!isClickInsideSidebar && !isClickOnToggle && window.innerWidth <= 768) {{
                sidebar.classList.remove('open');
            }}
        }});
    </script>
</body>
</html>"""
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)

def process_pdf(pdf_path, output_dir, doc_title):
    """Processa um PDF e gera o HTML"""
    print(f"\n📄 Processando: {os.path.basename(pdf_path)}")
    
    if not os.path.exists(pdf_path):
        print(f"  ❌ Arquivo não encontrado!")
        return False
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Extrai índice
    print("  📑 Extraindo índice...")
    toc = extract_toc_from_pdf(pdf_path)
    if toc:
        print(f"  ✓ Índice extraído: {len(toc)} seções")
    else:
        print("  ℹ️  Nenhum índice encontrado (será criado menu por páginas)")
    
    # Renderiza páginas como imagens
    print("  🖼️  Renderizando páginas...")
    image_paths = render_pdf_pages_as_images(pdf_path, output_dir)
    
    if not image_paths:
        print("  ❌ Não foi possível renderizar as páginas")
        return False
    
    # Gera HTML
    print("  🎨 Gerando HTML...")
    output_file = os.path.join(output_dir, "index.html")
    generate_html(os.path.basename(pdf_path), toc, image_paths, output_file, doc_title)
    
    print(f"  ✅ Concluído: {output_file}")
    return True

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 4:
        print("Uso: python3 gerar_guia_pdf.py <pdf_path> <output_dir> <doc_title>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_dir = sys.argv[2]
    doc_title = sys.argv[3]
    
    process_pdf(pdf_path, output_dir, doc_title)

