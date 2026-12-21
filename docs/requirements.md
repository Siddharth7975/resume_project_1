# Software Requirements Specification (SRS)
## AI Career Intelligence & Skill Gap Analyzer

**Version:** 1.0  
**Status:** Initial Development

## 1. Project Overview

AI Career Intelligence & Skill Gap Analyzer is a full-stack GenAI-powered platform designed to help students and job seekers evaluate their career readiness against specific job roles and job descriptions.

The platform analyzes resumes, extracts job requirements, identifies skill gaps, and generates personalized learning roadmaps.

It also provides an AI-powered Career Assistant that helps users understand their analysis and improve their career preparation.

## 2. Problem Statement

Students and job seekers often struggle to understand whether their existing skills and experience meet the requirements of a particular job role.

Manually comparing resumes with job descriptions is time-consuming and may overlook important skill gaps.

Existing resume analysis approaches can also incorrectly classify skills as missing simply because they are not explicitly mentioned in a resume.

This project aims to address these problems through structured document analysis, deterministic skill matching, and LLM-powered career recommendations.

## 3. Project Objectives

1. Automate resume information extraction.
2. Extract skills and qualifications from job descriptions.
3. Compare candidate capabilities against job requirements.
4. Distinguish between missing skills and skills not demonstrated in the resume.
5. Generate personalized learning roadmaps.
6. Track learning progress.
7. Provide an AI-powered career assistance experience.

## 4. Target Users

- College students preparing for placements.
- Fresh graduates searching for employment.
- Job seekers planning career transitions.
- Professionals identifying opportunities for skill development.

## 5. Functional Requirements

### FR-01: User Authentication

- Users should be able to register and log in.
- User accounts should have securely stored credentials.
- Users should only access their own career analysis and progress data.

### FR-02: Resume Upload

- Users should be able to upload resumes in PDF format.
- The application should validate file type and size.
- The system should extract text from uploaded PDFs.
- Invalid, corrupted, or unreadable PDFs should produce meaningful errors.

### FR-03: Resume Intelligence

- Extract candidate name and contact information when available.
- Identify educational qualifications.
- Extract technical and professional skills.
- Identify work experience, internships, and projects.
- Extract relevant evidence supporting identified skills.
- Return structured information using validated Pydantic schemas.

### FR-04: Job Intelligence

- Accept pasted job descriptions.
- Extract required technical skills.
- Extract preferred or optional skills.
- Identify educational and experience requirements.
- Identify job responsibilities.
- Return structured job requirements.

### FR-05: Skill Matching and Gap Analysis

- Compare resume skills against job requirements.
- Normalize different names representing the same skill.
- Identify demonstrated skills.
- Identify skills not demonstrated in the resume.
- Identify explicitly missing skills only when supported by reliable evidence.
- Consider experience and project evidence when evaluating skills.
- Generate an explainable skill matching report.

**Important classification principle:**

The system must distinguish:

1. Demonstrated: Resume contains relevant supporting evidence.
2. Not demonstrated: Resume does not contain sufficient evidence.
3. Explicitly missing: Reliable candidate information indicates the candidate lacks the skill.
4. Needs verification: Evidence is ambiguous or insufficient to determine proficiency.

Absence of a skill from a resume must never automatically establish that the candidate does not possess it.

### FR-06: Career Readiness Analysis

- Generate an overall job-readiness assessment.
- Identify strengths and weaknesses.
- Highlight important job requirements that need attention.
- Provide evidence-based explanations for the assessment.

### FR-07: Learning Roadmap Generation

- Generate personalized learning roadmaps based on identified gaps.
- Organize learning activities into achievable milestones.
- Recommend relevant learning resources.
- Define learning objectives and expected outcomes.
- Prioritize skills based on job relevance.

### FR-08: Progress Tracking

- Users should be able to mark learning activities as completed.
- Track completed and pending milestones.
- Calculate learning progress.
- Retrieve previously saved progress.

### FR-09: AI Career Assistant

- Provide an interactive career assistance interface.
- Answer questions using the user's career analysis and learning roadmap.
- Explain identified skill gaps.
- Recommend appropriate next learning activities.
- Use relevant career resources when available.
- Avoid presenting unsupported claims as facts.

## 6. Non-Functional Requirements

### NFR-01: Security
- Protect user information.
- Store API keys in environment variables.
- Validate uploaded files.
- Implement authentication and authorization.
- Prevent unauthorized access to user data.

### NFR-02: Reliability
- Handle invalid input and processing failures.
- Validate AI-generated structured outputs.
- Provide meaningful error messages.
- Avoid silently accepting malformed analysis results.

### NFR-03: Maintainability
- Follow modular backend architecture.
- Separate API routes, business logic, AI processing, and database operations.
- Use reusable services and schemas.

### NFR-04: Performance
- Avoid unnecessary LLM calls.
- Use deterministic processing wherever appropriate.
- Support asynchronous API operations when beneficial.

### NFR-05: Explainability
- Provide evidence for skill classifications.
- Make skill matching results understandable.
- Distinguish verified information from AI-generated recommendations.

## 7. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Styling | Tailwind CSS |
| Backend | Python, FastAPI |
| LLM | Gemini API |
| AI Framework | LangChain |
| Agent Workflow | LangGraph |
| Validation | Pydantic |
| PDF Processing | PyMuPDF |
| Database | PostgreSQL |
| Data Processing | Pandas |

## 8. Project Scope

### Included in Initial Version
- PDF resume processing.
- Job description analysis.
- Skill normalization and matching.
- Skill gap identification.
- Personalized learning roadmap.
- Progress tracking.
- AI Career Assistant.
- User authentication.

### Outside Initial Version
- Direct job applications.
- Automated recruitment and hiring decisions.
- Guaranteed job placement predictions.
- Real-time integration with every job portal.
- Automated verification of a candidate's actual proficiency.

## 9. Expected Outcome

A functional full-stack GenAI application that transforms resumes and job descriptions into structured career insights, explainable skill gap reports, and personalized learning recommendations.