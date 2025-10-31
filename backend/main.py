from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.db import SessionLocal, PDFReport, init_db
from backend.pdf_utils import compare_pdfs
import tempfile
import os
import uuid

# FastAPI app
app = FastAPI()

# Initialize database tables
init_db()


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/compare-pdfs/")
async def compare_pdfs_api(
    file1: UploadFile = File(...),
    file2: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Compare two uploaded PDF files, generate report, and save in PostgreSQL.
    """

    # Save uploaded files into temporary paths (cross-platform safe)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp1:
        pdf1_path = tmp1.name
        tmp1.write(await file1.read())

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp2:
        pdf2_path = tmp2.name
        tmp2.write(await file2.read())

    try:
        # Compare PDFs
        report_data = compare_pdfs(pdf1_path, pdf2_path)

        # Create DB entry
        report = PDFReport(**report_data)
        db.add(report)
        db.commit()
        db.refresh(report)

        return {"report_id": str(report.id), **report_data}

    finally:
        # Cleanup temp files
        if os.path.exists(pdf1_path):
            os.remove(pdf1_path)
        if os.path.exists(pdf2_path):
            os.remove(pdf2_path)


@app.get("/reports/{report_id}")
def get_report(report_id: str, db: Session = Depends(get_db)):
    """
    Fetch an existing report from PostgreSQL by its UUID.
    """
    report = db.query(PDFReport).filter(PDFReport.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    return {
        "report_id": str(report.id),
        "total_words_old": report.total_words_old,
        "total_words_new": report.total_words_new,
        "changed_words": report.changed_words,
        "unchanged_words": report.unchanged_words,
        "is_changed": report.is_changed,
    }
