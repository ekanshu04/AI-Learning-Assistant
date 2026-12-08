from fastapi import APIRouter,UploadFile,File
from app.services.pdf_service import save_pdf,extract_text_from_pdf
from app.services.summary_service import generate_summary
from app.services.chunking_service import create_chunks
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import VectorStore

router = APIRouter()
vector_store = VectorStore()

@router.post("/upload")
async def upload_pdf(file : UploadFile = File(...)):

    result = await save_pdf(file)

    pdf_path = "uploads/"+file.filename
    text = extract_text_from_pdf(pdf_path)
    
    chunks = create_chunks(text)

    embeddings = generate_embeddings(chunks)

    vector_store.create_index(embeddings, chunks)

    summary = generate_summary(text)

    return {
        "message": result["message"],
        "filename": result["filename"],
        "summary": summary
    }
