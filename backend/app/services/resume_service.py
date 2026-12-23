
from sqlalchemy.orm import Session

from app.services.pdf_service import extract_text_from_pdf
from app.agents.resume_intelligence import extract_resume_profile
from app.schemas.resume import ResumeProfile
from app.models.resume import Resume


async def process_resume(
    pdf_bytes: bytes,
    filename: str,
    db: Session
) -> ResumeProfile:

    # 1. Extract text from PDF
    resume_text = extract_text_from_pdf(pdf_bytes)

    # 2. Extract structured information using Gemini
    resume_profile = await extract_resume_profile(resume_text)

    # 3. Convert Pydantic model into a dictionary
    profile_data = resume_profile.model_dump(mode="json")

    # 4. Create database record
    db_resume = Resume(
        filename=filename,
        extracted_text=resume_text,
        profile=profile_data
    )

    # 5. Save to PostgreSQL
    try:
        db.add(db_resume)
        db.commit()
        db.refresh(db_resume)

    except Exception:
        db.rollback()
        raise

    return resume_profile
