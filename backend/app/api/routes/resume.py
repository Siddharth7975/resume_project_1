
import logging

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.resume_service import process_resume
from app.services.pdf_service import PDFExtractionError, EmptyPDFError
from app.schemas.resume import ResumeProfile

router = APIRouter()

logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/upload", response_model=ResumeProfile)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    try:
        # 1. Read uploaded PDF
        pdf_bytes = await file.read(MAX_FILE_SIZE + 1)

        # 2. Validate file size
        if len(pdf_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="PDF exceeds the 10 MB limit."
            )

        # 3. Validate PDF signature
        if not pdf_bytes.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file."
            )

        # 4. Process resume and save it to PostgreSQL
        profile = await process_resume(
            pdf_bytes=pdf_bytes,
            filename=file.filename,
            db=db
        )

        logger.info("Resume saved successfully in PostgreSQL")

        # 5. Return structured profile
        return profile

    except HTTPException:
        raise

    except EmptyPDFError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except PDFExtractionError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        logger.exception("Resume processing or database saving failed")

        raise HTTPException(
            status_code=502,
            detail="Resume processing failed. Please try again."
        )

    finally:
        await file.close()
