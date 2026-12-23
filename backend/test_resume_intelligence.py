
import asyncio

from app.agents.resume_intelligence import extract_resume_profile
from app.services.pdf_service import extract_text_from_pdf


async def main():

    with open("sid_latest_Resume.pdf", "rb") as file:
        pdf_bytes = file.read()

    resume_text = extract_text_from_pdf(pdf_bytes)

    profile = await extract_resume_profile(resume_text)

    print("\nRESUME INTELLIGENCE RESULT")
    print("=" * 50)

    print(profile.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
