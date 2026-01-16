#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Markdown 파일을 PDF로 변환하는 스크립트
"""
import sys
import io

# UTF-8 인코딩 설정
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

try:
    from markdown_pdf import MarkdownPdf, Section
    
    def convert_md_to_pdf(md_file, pdf_file):
        """Markdown 파일을 PDF로 변환"""
        pdf = MarkdownPdf(toc_level=2)
        pdf.add_section(Section(md_file, toc=False))
        pdf.save(pdf_file)
        print(f"PDF 파일이 생성되었습니다: {pdf_file}")
    
    if __name__ == "__main__":
        md_file = "USER_MANUAL.md"
        pdf_file = "USER_MANUAL.pdf"
        
        try:
            convert_md_to_pdf(md_file, pdf_file)
        except Exception as e:
            print(f"오류 발생: {e}")
            sys.exit(1)
except ImportError:
    print("markdown-pdf 패키지가 설치되지 않았습니다.")
    print("pip install markdown-pdf로 설치해주세요.")
    sys.exit(1)
