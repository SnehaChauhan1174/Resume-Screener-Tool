from fastapi import FastAPI,UploadFile,File,Form
from extractor import extract_text
from similarity import compute_similarity

app=FastAPI(title="Resume Analyzer")

@app.post("/analyze")
async def analyze_resme(
    resume:UploadFile=File(...),
    job_description:str=Form(...)
):
    resume_text=extract_text(resume.file)
    score=compute_similarity(resume_text,job_description)

    return{"similarity_score":score}