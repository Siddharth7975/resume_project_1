
from pydantic import BaseModel, Field


class Education(BaseModel):
    degree: str | None = None
    field_of_study: str | None = None
    institution: str | None = None
    graduation_year: str | None = None


class Skill(BaseModel):
    name: str

    category: str | None = None

    evidence: str | None = None

    evidence_type: str = Field(
        description=(
            "How the skill appears in the resume: "
            "project, work_experience, certification, "
            "skills_section, or other."
        )
    )


class Project(BaseModel):
    name: str

    description: str | None = None

    technologies: list[str] = Field(
        default_factory=list
    )


class Experience(BaseModel):
    job_title: str | None = None

    company: str | None = None

    duration: str | None = None

    responsibilities: list[str] = Field(
        default_factory=list
    )


class ResumeProfile(BaseModel):

    candidate_name: str | None = None

    email: str | None = None

    phone: str | None = None

    education: list[Education] = Field(
        default_factory=list
    )

    skills: list[Skill] = Field(
        default_factory=list
    )

    projects: list[Project] = Field(
        default_factory=list
    )

    experience: list[Experience] = Field(
        default_factory=list
    )
