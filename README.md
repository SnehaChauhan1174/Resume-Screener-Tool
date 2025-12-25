# Resume Analyzer (Backend Only)

A minimal web application that analyzes resumes against a job description using TF-IDF similarity.

## Features

- Upload a resume in PDF format
- Paste a job description
- Backend extracts text from PDF
- Computes similarity score between resume and job description
- Returns result via API

## Tech Stack

- **Backend:** FastAPI
- **NLP:** scikit-learn TF-IDF
- **PDF parsing:** pdfplumber


## Getting Started

1. Clone the repository:
      git clone <your-repo-url>
      cd resume-analyzer

2. Create a virtual environment:
      python -m venv venv
      venv\Scripts\activate 

3.Install dependencies:
     pip install -r requirements.txt
     Run the FastAPI backend:
     uvicorn app:app --reload

4.Test API with Swagger UI:
    Open http://127.0.0.1:8000/docs in your browser → /analyze endpoint → upload PDF + paste JD → see similarity score.
