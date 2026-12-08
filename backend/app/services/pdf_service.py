import os
import fitz

async def save_pdf(file):
    upload_folder = "uploads"

    os.makedirs(upload_folder,exist_ok=True)

    file_path = os.path.join(upload_folder,file.filename)

    with open(file_path,"wb") as f:
        content = await file.read()
        f.write(content)

    return{
        "message" : "PDF file uploaded successfully",
        "filename" : file.filename
    }     

def extract_text_from_pdf(pdf_path: str) -> str:
    text = ""

    with fitz.open(pdf_path) as document:
        for page in document:
            text += page.get_text() + "\n"

    return text.strip()        
