# System Architecture
## AI Career Intelligence & Skill Gap Analyzer

**Version:** 1.0  
**Architecture Style:** Modular Monolith with Layered Architecture

## 1. Architecture Overview

The application follows a modular monolithic architecture.

The backend is divided into independent modules based on business responsibilities.

The frontend communicates with the backend through REST APIs.

AI-powered processing is separated from deterministic business logic to improve maintainability, reliability, and explainability.

## 2. High-Level Architecture

```text
                 USER
                   |
                   v
          REACT FRONTEND
          (Tailwind CSS)
                   |
                   v
             FASTAPI
            BACKEND API
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
     RESUME       JOB         AUTH
   INTELLIGENCE INTELLIGENCE  MODULE
       |           |
       v           v
    STRUCTURED  STRUCTURED
    RESUME DATA JOB DATA
       |           |
       +-----+-----+
             |
             v
       SKILL ENGINE
             |
             v
       GAP ANALYSIS
             |
             v
       ROADMAP ENGINE
             |
             v
      PROGRESS TRACKER
             |
             v
       CAREER ASSISTANT
             |
             v
         POSTGRESQL
```

## 3. Frontend Architecture

**Technology:** React.js + Tailwind CSS

Responsibilities:

- User registration and authentication.
- Resume upload interface.
- Job description input.
- Career analysis dashboard.
- Skill gap visualization.
- Learning roadmap interface.
- Progress tracking dashboard.
- AI Career Assistant chat interface.

The frontend communicates with FastAPI using HTTP requests.

## 4. Backend Architecture

**Technology:** Python + FastAPI

The backend contains the following modules.

### 4.1 Resume Module

Responsibilities:

- Receive uploaded PDF resumes.
- Validate uploaded files.
- Extract text using PyMuPDF.
- Pass extracted text to Resume Intelligence.
- Store extracted information.

### 4.2 Resume Intelligence

This module focuses exclusively on understanding candidate information.

Processing pipeline:

```text
PDF Resume
    |
    v
Text Extraction
    |
    v
Text Cleaning
    |
    v
Gemini API
    |
    v
Structured Extraction
    |
    v
Pydantic Validation
    |
    v
Structured Resume Data
```

Expected output includes:

- Candidate information.
- Education.
- Technical skills.
- Professional skills.
- Projects.
- Internships.
- Work experience.
- Evidence supporting identified skills.

### 4.3 Job Analysis Module

Responsibilities:

- Accept job descriptions.
- Process job description text.
- Extract required and preferred skills.
- Identify qualifications and experience requirements.
- Generate structured job requirement data.

Processing pipeline:

```text
Job Description
      |
      v
Text Processing
      |
      v
Gemini API
      |
      v
Structured Extraction
      |
      v
Pydantic Validation
      |
      v
Structured Job Data
```

### 4.4 Skill Engine

The Skill Engine performs deterministic skill matching and gap analysis.

Responsibilities:

- Normalize skill names.
- Match equivalent skill names.
- Compare candidate skills with job requirements.
- Evaluate supporting resume evidence.
- Classify skill status.
- Generate explainable results.

Skill classification:

| Status | Meaning |
|---|---|
| Demonstrated | Relevant resume evidence exists. |
| Not demonstrated | Resume does not establish the skill. |
| Explicitly missing | Reliable information establishes that the candidate lacks it. |
| Needs verification | Available evidence is ambiguous. |

The engine should not treat missing resume information as proof that a candidate lacks a skill.

LLMs may assist with extracting or interpreting evidence, but final matching rules should be implemented using deterministic Python logic wherever possible.

### 4.5 Roadmap Module

Responsibilities:

- Receive skill gap analysis.
- Prioritize skills.
- Generate learning milestones.
- Recommend learning resources.
- Organize tasks into a personalized roadmap.

Gemini can assist in generating contextual recommendations, while Python handles validation and roadmap organization.

### 4.6 Progress Module

Responsibilities:

- Store learning progress.
- Update milestone completion.
- Retrieve progress information.
- Calculate completion percentages.

### 4.7 Career Assistant Module

Responsibilities:

- Answer user career-related questions.
- Access relevant career analysis and roadmap information.
- Use relevant resources to generate grounded responses.
- Maintain appropriate conversation context.

RAG and tool calling can be introduced where they provide genuine value.

LangGraph will be used when the assistant requires multi-step stateful workflows.

### 4.8 Authentication Module

Responsibilities:

- User registration.
- User login.
- Password hashing.
- Token-based authentication.
- User authorization.

## 5. Data Flow

### Resume Analysis Flow

1. User uploads a resume.
2. React sends the PDF to the resume API.
3. FastAPI validates the uploaded file.
4. PyMuPDF extracts resume text.
5. Resume Intelligence extracts structured candidate information.
6. Pydantic validates the result.
7. Structured resume data is stored in PostgreSQL.

### Job Analysis Flow

1. User submits a job description.
2. FastAPI receives the text.
3. Job Intelligence extracts job requirements.
4. Pydantic validates the structured output.
5. Job information is stored in PostgreSQL.

### Career Analysis Flow

1. The user selects a resume and analyzed job description.
2. The Skill Engine retrieves both structured datasets.
3. Skills are normalized.
4. Candidate evidence is matched against job requirements.
5. Skill statuses are classified.
6. An explainable analysis report is generated.
7. Results are stored in PostgreSQL.

### Roadmap Flow

1. Retrieve the skill gap report.
2. Prioritize identified gaps.
3. Generate learning milestones.
4. Validate roadmap structure.
5. Store the roadmap.
6. Display it on the frontend.

## 6. Database Architecture

**Database:** PostgreSQL

Initial planned entities:

| Entity | Responsibility |
|---|---|
| users | User account information |
| resumes | Uploaded resume metadata |
| resume_profiles | Structured extracted candidate information |
| jobs | Job description information |
| job_requirements | Extracted job requirements |
| analyses | Career analysis results |
| skill_evidence | Evidence supporting candidate skills |
| roadmaps | Generated learning roadmaps |
| roadmap_tasks | Individual learning milestones |
| progress | Learning completion records |
| conversations | Assistant conversation history |

Relationships and exact database schemas will be defined during database implementation.

## 7. API Architecture

| Method | Endpoint | Responsibility |
|---|---|---|
| POST | /api/resume/upload | Upload resume |
| GET | /api/resume/{resume_id} | Retrieve resume |
| POST | /api/jobs/analyze | Analyze job description |
| POST | /api/analysis/create | Generate career analysis |
| GET | /api/analysis/{analysis_id} | Retrieve analysis |
| POST | /api/roadmap/generate | Generate roadmap |
| GET | /api/roadmap/{roadmap_id} | Retrieve roadmap |
| POST | /api/assistant/chat | Career assistant |
| POST | /api/progress/update | Update learning progress |
| GET | /api/progress/{user_id} | Retrieve learning progress |

## 8. AI Architecture

The project uses Gemini as the primary LLM.

LangChain will provide integrations and structured LLM processing.

Pydantic will validate structured outputs.

LangGraph will coordinate multi-step AI workflows where required.

The architecture follows these principles:

1. Separate resume understanding from job understanding.
2. Use structured outputs instead of unstructured text wherever possible.
3. Validate every important AI-generated result.
4. Use deterministic Python logic for skill normalization and matching.
5. Preserve supporting evidence for skill classifications.
6. Avoid unnecessary LLM calls.
7. Keep AI workflows separate from API routes.

## 9. Security and Error Handling

- Validate uploaded file types and sizes.
- Protect API credentials through environment variables.
- Hash passwords before database storage.
- Apply authentication and authorization.
- Prevent unauthorized access to user resources.
- Validate external LLM responses.
- Handle API failures and processing errors.
- Avoid logging sensitive resume information.

## 10. Future Improvements

- Retrieval-Augmented Generation for career resources.
- Advanced embedding-based skill similarity.
- More sophisticated LangGraph workflows.
- Resume analysis evaluation datasets.
- Improved career recommendation systems.
- Background processing for large document workloads.