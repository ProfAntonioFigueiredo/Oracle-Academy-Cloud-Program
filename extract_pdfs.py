#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para extrair conteúdo completo de PDFs e converter para HTML em português
"""

import sys
import os
from pathlib import Path
try:
    from pypdf import PdfReader
    from pypdf.generic import RectangleObject
except ImportError:
    try:
        from PyPDF2 import PdfReader
    except ImportError:
        print("Erro: Biblioteca pypdf não encontrada. Execute: pip3 install pypdf")
        sys.exit(1)

def extract_text_from_pdf(pdf_path):
    """Extrai todo o texto de um PDF"""
    try:
        reader = PdfReader(pdf_path)
        text_content = []
        
        for page_num, page in enumerate(reader.pages, 1):
            try:
                text = page.extract_text()
                if text.strip():
                    text_content.append(f"=== PÁGINA {page_num} ===\n{text}\n")
            except Exception as e:
                text_content.append(f"=== PÁGINA {page_num} ===\n[Erro ao extrair texto: {str(e)}]\n")
        
        return "\n".join(text_content)
    except Exception as e:
        return f"Erro ao processar PDF: {str(e)}"

def extract_images_from_pdf(pdf_path, output_dir):
    """Extrai imagens de um PDF"""
    try:
        reader = PdfReader(pdf_path)
        images = []
        pdf_name = Path(pdf_path).stem
        
        for page_num, page in enumerate(reader.pages, 1):
            try:
                if '/XObject' in page['/Resources']:
                    xObject = page['/Resources']['/XObject'].get_object()
                    
                    for obj in xObject:
                        if xObject[obj]['/Subtype'] == '/Image':
                            try:
                                size = (xObject[obj]['/Width'], xObject[obj]['/Height'])
                                data = xObject[obj].get_data()
                                
                                # Determinar extensão
                                if xObject[obj]['/Filter'] == '/DCTDecode':
                                    ext = '.jpg'
                                elif xObject[obj]['/Filter'] == '/FlateDecode':
                                    ext = '.png'
                                else:
                                    ext = '.png'
                                
                                img_filename = f"{pdf_name}_page{page_num}_img{len(images)+1}{ext}"
                                img_path = os.path.join(output_dir, img_filename)
                                
                                with open(img_path, 'wb') as img_file:
                                    img_file.write(data)
                                
                                images.append({
                                    'page': page_num,
                                    'filename': img_filename,
                                    'path': img_path
                                })
                            except Exception as e:
                                print(f"Erro ao extrair imagem da página {page_num}: {e}")
            except Exception as e:
                pass  # Página pode não ter imagens
        
        return images
    except Exception as e:
        print(f"Erro ao extrair imagens: {e}")
        return []

def process_pdf_file(pdf_path, output_dir):
    """Processa um arquivo PDF completo"""
    pdf_name = Path(pdf_path).stem
    print(f"Processando: {pdf_name}")
    
    # Criar diretório para imagens
    images_dir = os.path.join(output_dir, "images", pdf_name)
    os.makedirs(images_dir, exist_ok=True)
    
    # Extrair texto
    text = extract_text_from_pdf(pdf_path)
    
    # Extrair imagens
    images = extract_images_from_pdf(pdf_path, images_dir)
    
    # Salvar texto extraído
    text_file = os.path.join(output_dir, f"{pdf_name}_texto_extraido.txt")
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write(text)
    
    return {
        'name': pdf_name,
        'text': text,
        'images': images,
        'text_file': text_file
    }

if __name__ == "__main__":
    # Lista de PDFs a processar (primeira fase)
    pdfs_phase1 = [
        "1-APEX_Instructor_Guide.pdf",
        "2-APEX_Creating a simple Autonomous Database application in Oracle APEX.pdf",
        "3-APEX_Transfer_Schema_Data_and_Applications_In_Apex.pdf",
        "4-APEX_Sharing_Autonomous_Database_Instance_with_Learners_Using_APEX.pdf",
        "5-Autonomous Database Startup Guide.pdf",
        "6-SQL Developer Startup Guide.pdf",
        "7-Autonomous Database com AgentAI.pdf"
    ]
    
    output_dir = "material_extraido"
    os.makedirs(output_dir, exist_ok=True)
    
    results = []
    for pdf_file in pdfs_phase1:
        if os.path.exists(pdf_file):
            result = process_pdf_file(pdf_file, output_dir)
            results.append(result)
            print(f"✓ Concluído: {pdf_file}")
        else:
            print(f"✗ Arquivo não encontrado: {pdf_file}")
    
    print(f"\nProcessamento concluído! {len(results)} arquivos processados.")
    print(f"Resultados salvos em: {output_dir}")


