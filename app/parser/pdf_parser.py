import fitz
import re
import pdfplumber
def parse_pdf(pdf_path):
    document = fitz.open(pdf_path)

    sections = []

    heading_pattern = r'^\d+(\.\d+)*'

    current_heading = None
    current_content = ""

    for page in document:

        lines = page.get_text().split("\n")

        for line in lines:

            line = line.strip()

            if not line:
                continue

            if re.match(heading_pattern, line):

                if current_heading:

                    sections.append({
                        "heading": current_heading,
                        "content": current_content.strip()
                    })

                current_heading = line
                current_content = ""

            else:
                current_content += line + " "

    if current_heading:
        sections.append({
            "heading": current_heading,
            "content": current_content.strip()
        })

    return sections

def extract_tables(pdf_path):
    tables = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_no, page in enumerate(pdf.pages, start=1):
            extracted = page.extract_tables()

            for table in extracted:
                tables.append({
                    "page": page_no,
                    "table": table
                })

    return tables

def extract_metadata(pdf_path):
    document = fitz.open(pdf_path)

    metadata = {
        "title": document.metadata.get("title"),
        "author": document.metadata.get("author"),
        "subject": document.metadata.get("subject"),
        "creator": document.metadata.get("creator"),
        "producer": document.metadata.get("producer"),
        "pages": document.page_count
    }

    document.close()

    return metadata