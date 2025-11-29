#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Markdown转Word工具
用于将API文档从Markdown格式转换为Word格式
"""

import os
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.shared import OxmlElement, qn

def add_hyperlink(paragraph, text, url):
    """向文档添加超链接"""
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rStyle = OxmlElement("w:rStyle")
    rStyle.set(qn("w:val"), "Hyperlink")
    rPr.append(rStyle)
    run.append(rPr)
    rText = OxmlElement("w:t")
    rText.text = text
    run.append(rText)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)
    return hyperlink

def process_markdown_table(lines, doc, start_idx):
    """处理Markdown表格"""
    # 查找表格结束位置
    end_idx = start_idx
    while end_idx < len(lines) and ('|' in lines[end_idx] or lines[end_idx].strip() == ''):
        end_idx += 1
    
    # 提取表格内容
    table_lines = [line.strip() for line in lines[start_idx:end_idx] if line.strip()]
    if len(table_lines) < 2:  # 至少需要标题行和分隔行
        return start_idx
    
    # 解析表头
    headers = [cell.strip() for cell in table_lines[0].split('|') if cell.strip()]
    
    # 创建表格
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # 设置表头
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        hdr_cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        for paragraph in hdr_cells[i].paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
    
    # 添加表格数据行（跳过分隔行）
    for row_data in table_lines[2:]:
        cells = [cell.strip() for cell in row_data.split('|') if cell.strip()]
        if len(cells) > 0:
            row_cells = table.add_row().cells
            for i, cell_content in enumerate(cells):
                if i < len(row_cells):
                    row_cells[i].text = cell_content
                    row_cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    
    return end_idx

def process_markdown_code(lines, doc, start_idx):
    """处理Markdown代码块"""
    # 查找代码块结束位置
    end_idx = start_idx + 1
    while end_idx < len(lines) and not lines[end_idx].strip().startswith('```'):
        end_idx += 1
    
    # 提取代码内容
    code_lines = lines[start_idx+1:end_idx]
    code_text = '\n'.join(code_lines)
    
    # 添加代码块
    code_paragraph = doc.add_paragraph()
    code_run = code_paragraph.add_run(code_text)
    code_run.font.name = 'Consolas'
    code_run.font.size = docx.shared.Pt(9)
    
    # 设置代码块样式
    shading_elm = OxmlElement("w:shd")
    shading_elm.set(qn("w:fill"), "F5F5F5")
    code_run._r.get_or_add_rPr().append(shading_elm)
    
    return end_idx + 1

def markdown_to_word(md_file_path, docx_file_path):
    """将Markdown文件转换为Word文档"""
    print(f"正在读取Markdown文件: {md_file_path}")
    
    # 读取Markdown文件
    with open(md_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # 创建Word文档
    doc = Document()
    
    # 设置文档标题
    doc.add_heading('爱的回忆网站 API 文档', 0)
    
    # 处理Markdown内容
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        # 跳过空行
        if not line:
            i += 1
            continue
        
        # 处理标题
        if line.startswith('#'):
            level = len(line.split(' ')[0])
            title_text = line[level:].strip()
            doc.add_heading(title_text, level)
            i += 1
        
        # 处理表格
        elif '|' in line and (i + 1 < len(lines) and lines[i+1].strip().startswith('|-')):
            i = process_markdown_table(lines, doc, i)
        
        # 处理代码块
        elif line.startswith('```'):
            i = process_markdown_code(lines, doc, i)
        
        # 处理普通段落
        else:
            # 处理列表项
            if line.startswith('- ') or line.startswith('* '):
                doc.add_paragraph(line[2:], style='List Bullet')
            elif line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. '):
                doc.add_paragraph(line[3:], style='List Number')
            # 处理加粗文本
            elif '**' in line:
                para = doc.add_paragraph()
                parts = line.split('**')
                for j, part in enumerate(parts):
                    run = para.add_run(part)
                    if j % 2 == 1:  # 奇数部分是加粗的
                        run.bold = True
            # 处理普通文本
            else:
                doc.add_paragraph(line)
            i += 1
    
    # 保存Word文档
    doc.save(docx_file_path)
    print(f"Word文档已保存: {docx_file_path}")

if __name__ == "__main__":
    # 检查是否已安装python-docx
    try:
        import docx
    except ImportError:
        print("错误: 请先安装python-docx库")
        print("可以通过以下命令安装: pip install python-docx")
        exit(1)
    
    # 设置文件路径
    md_file = os.path.join(os.path.dirname(__file__), 'API文档.md')
    docx_file = os.path.join(os.path.dirname(__file__), 'API文档.docx')
    
    # 执行转换
    markdown_to_word(md_file, docx_file)
    print("转换完成！")
