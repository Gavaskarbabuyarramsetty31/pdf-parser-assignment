from fastapi import APIRouter, UploadFile, File
from app.parser.pdf_parser import parse_pdf,extract_tables,extract_metadata
import os



router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    folder = "data"
    os.makedirs(folder, exist_ok=True)

    pdf_path = os.path.join(folder, file.filename)

    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    sections =parse_pdf(pdf_path)
    tables = extract_tables(pdf_path)
    metadata=extract_metadata(pdf_path)

    return {
        "filename": file.filename,
        "sections": sections,
        "tables":tables,
        "metadata":metadata
    }