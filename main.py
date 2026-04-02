
from fastapi import FastAPI
from schemas import ResumeRequest, ResumeResponse
from model import ResumeMatcher
from skill_extractor import extract_skills
from utils import clean_text

app = FastAPI(title="AI Resume Screening System")

matcher = ResumeMatcher()

@app.get("/")
def home():
    return {"message": "AI Resume Screening System Running"}

@app.post("/match_resume", response_model=ResumeResponse)
def match_resume(data: ResumeRequest):

    name = data.name
    resume = clean_text(data.resume_text)
    job = clean_text(data.job_description)

    score = matcher.calculate_similarity(resume, job)

    skills = extract_skills(resume)

    return ResumeResponse(
        name=name,
        match_score=round(score,2),
        skills_found=skills
    )
