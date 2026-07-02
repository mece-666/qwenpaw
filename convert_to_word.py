#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M5 测试报告 - Markdown 转 Word 转换脚本

此脚本将 M5 测试报告的 Markdown 文件转换为 Word (.docx) 格式。
需要先安装依赖：pip install python-docx markdown

使用方法:
    python convert_to_word.py
"""

import os
import sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
import re


class MarkdownToWord:
    """Markdown 转 Word 转换器"""
    
    def __init__(self):
        self.doc = Document()
        # 设置中文字体
        self.doc.styles['Normal'].font.name = '微软雅黑'
        self.doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        
    def add_heading(self, text, level=1):
        """添加标题"""
        if level == 1:
            heading = self.doc.add_heading(text, level=1)
            heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
            heading.runs[0].font.size = Pt(22)
            heading.runs[0].font.bold = True
            heading.runs[0].font.color.rgb = RGBColor(44, 62, 80)
        elif level == 2:
            heading = self.doc.add_heading(text, level=2)
            heading.runs[0].font.size = Pt(16)
            heading.runs[0].font.bold = True
            heading.runs[0].font.color.rgb = RGBColor(52, 73, 94)
        elif level == 3:
            heading = self.doc.add_heading(text, level=3)
            heading.runs[0].font.size = Pt(14)
            heading.runs[0].font.bold = True
            heading.runs[0].font.color.rgb = RGBColor(52, 73, 94)
        else:
            heading = self.doc.add_heading(text, level=level)
            
    def add_paragraph(self, text, style='Normal'):
        """添加段落"""
        p = self.doc.add_paragraph(text, style=style)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        return p
        
    def add_table_from_markdown(self, lines):
        """从 Markdown 表格创建 Word 表格"""
        # 解析 Markdown 表格
        headers = []
        rows = []
        in_table = False
        
        for line in lines:
            line = line.strip()
            if '|' in line and not line.startswith('|---'):
                cells = [cell.strip() for cell in line.split('|')[1:-1]]
                if not in_table:
                    headers = cells
                    in_table = True
                else:
                    rows.append(cells)
        
        # 创建 Word 表格
        if headers:
            table = self.doc.add_table(rows=len(rows) + 1, cols=len(headers))
            table.style = 'Table Grid'
            
            # 填充表头
            for i, header in enumerate(headers):
                cell = table.cell(0, i)
                cell.text = header
                cell.paragraphs[0].runs[0].font.bold = True
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            # 填充数据行
            for row_idx, row_data in enumerate(rows):
                for col_idx, cell_data in enumerate(row_data):
                    cell = table.cell(row_idx + 1, col_idx)
                    cell.text = cell_data
                    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                    
            self.doc.add_paragraph()  # 表格后空行
    
    def parse_markdown_file(self, md_path):
        """解析 Markdown 文件"""
        with open(md_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i].strip()
            
            # 跳过 YAML front matter
            if line.startswith('---'):
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('---'):
                    i += 1
                i += 1
                continue
            
            # 处理标题
            if line.startswith('# '):
                self.add_heading(line[2:].strip(), level=1)
            elif line.startswith('## '):
                self.add_heading(line[3:].strip(), level=2)
            elif line.startswith('### '):
                self.add_heading(line[4:].strip(), level=3)
            elif line.startswith('#### '):
                self.add_heading(line[5:].strip(), level=4)
            
            # 处理列表
            elif line.startswith('- ') or line.startswith('* '):
                p = self.add_paragraph(line[2:].strip())
                p.style = 'List Bullet'
            
            # 处理代码块（简化处理）
            elif line.startswith('```'):
                i += 1
                code_lines = []
                while i < len(lines) and not lines[i].strip().startswith('```'):
                    code_lines.append(lines[i])
                    i += 1
                if code_lines:
                    p = self.add_paragraph('\n'.join(code_lines))
                    p.style = 'No Spacing'
                    for run in p.runs:
                        run.font.name = 'Consolas'
                        run.font.size = Pt(9)
            
            # 处理表格
            elif '|' in line and i + 1 < len(lines) and '|---' in lines[i + 1]:
                table_lines = []
                while i < len(lines) and '|' in lines[i]:
                    table_lines.append(lines[i])
                    i += 1
                self.add_table_from_markdown(table_lines)
                continue
            
            # 处理普通段落
            elif line and not line.startswith('>'):
                # 处理粗体和斜体
                text = line
                text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)  # 粗体
                text = re.sub(r'\*(.+?)\*', r'\1', text)      # 斜体
                
                p = self.add_paragraph(text)
                
                # 处理引用
                if line.startswith('>'):
                    p.style = 'Quote'
            
            i += 1
    
    def convert_file(self, md_path, output_path):
        """转换单个文件"""
        print(f"正在转换: {md_path}")
        
        # 创建新文档
        self.doc = Document()
        self.doc.styles['Normal'].font.name = '微软雅黑'
        self.doc.styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
        
        # 解析并转换
        self.parse_markdown_file(md_path)
        
        # 保存
        self.doc.save(output_path)
        print(f"[OK] 已保存: {output_path}")
        
    def convert_all_reports(self, base_dir):
        """转换所有测试报告"""
        base_path = Path(base_dir)
        output_dir = base_path / "word_reports"
        output_dir.mkdir(exist_ok=True)
        
        # 定义要转换的文件
        files_to_convert = [
            ("M5_测试报告_售前演示助手.md", "M5_测试报告_售前演示助手.docx"),
            ("M5_测试截图指南.md", "M5_测试截图指南.docx"),
            ("M5_快速开始.md", "M5_快速开始.docx"),
            ("M5_交付物总览.md", "M5_交付物总览.docx"),
        ]
        
        print("\n" + "="*60)
        print("开始转换 M5 测试报告为 Word 格式")
        print("="*60 + "\n")
        
        for md_file, docx_file in files_to_convert:
            md_path = base_path / md_file
            docx_path = output_dir / docx_file
            
            if md_path.exists():
                try:
                    self.convert_file(md_path, docx_path)
                except Exception as e:
                    print(f"[ERROR] 转换失败: {md_file} - {str(e)}")
            else:
                print(f"[WARN] 文件不存在: {md_file}")
        
        print("\n" + "="*60)
        print(f"转换完成！Word 文档保存在: {output_dir}")
        print("="*60 + "\n")
        
        return str(output_dir)


def main():
    """主函数"""
    # 获取当前脚本所在目录
    script_dir = Path(__file__).parent.absolute()
    
    # 创建转换器
    converter = MarkdownToWord()
    
    # 转换所有报告
    output_dir = converter.convert_all_reports(script_dir)
    
    print(f"\n[INFO] Word 文档本地地址:")
    print(f"   {output_dir}")
    print(f"\n[INFO] 生成的文件:")
    for file in Path(output_dir).glob("*.docx"):
        print(f"   - {file.name}")
    
    print(f"\n[TIP] 提示:")
    print(f"   1. 使用 Microsoft Word 或 WPS Office 打开这些文件")
    print(f"   2. 可以根据需要进一步编辑和格式化")
    print(f"   3. 建议检查表格和代码块的格式是否正确")


if __name__ == "__main__":
    main()
