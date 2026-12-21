
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pypdf import PdfReader
from io import BytesIO

app = FastAPI(title="DocuMind AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "DocuMind AI Backend Running"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed")

    content = await file.read()

    try:
        reader = PdfReader(BytesIO(content))
        extracted_text = ""

        for page in reader.pages:
            extracted_text += page.extract_text() or ""

        return {
            "filename": file.filename,
            "total_pages": len(reader.pages),
            "extracted_text": extracted_text
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
