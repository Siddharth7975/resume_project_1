
import logging

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from app.core.config import settings
from app.schemas.resume import ResumeProfile


logger = logging.getLogger(__name__)


def get_resume_extraction_chain():

    if not settings.gemini_api_key:
        raise ValueError("Gemini API key is not configured.")

    model = ChatGoogleGenerativeAI(
        model=settings.gemini_model,
        api_key=settings.gemini_api_key
    )

    structured_model = model.with_structured_output(
        ResumeProfile,
        method="json_schema"
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are an expert resume information extraction system.

            Extract information only from the supplied resume.

            Rules:
            1. Never invent candidate information.
            2. Do not infer skills without resume evidence.
            3. Preserve the candidate's original information.
            4. Extract education, skills, projects and experience.
            5. For every skill, provide supporting resume evidence.
            6. Identify whether evidence comes from a project,
               work experience, certification, or skills section.
            7. If information is unavailable, use None or an
               empty list as appropriate.
            8. Do not confuse a listed skill with proven expertise.
            """
        ),
        (
            "human",
            """
            Extract the structured candidate profile
            from the following resume:

            {resume_text}
            """
        )
    ])

    return prompt | structured_model


async def extract_resume_profile(resume_text: str) -> ResumeProfile:

    if not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    chain = get_resume_extraction_chain()

    try:
        result = await chain.ainvoke({
            "resume_text": resume_text
        })

        logger.info("Resume intelligence extraction completed")

        return result

    except Exception:
        logger.exception("Resume intelligence extraction failed")
        raise
