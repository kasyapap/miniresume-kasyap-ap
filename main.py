from fastapi import FastAPI, UploadFile, File, HTTPException, Form, status
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
import os

app = FastAPI(title="Mini Resume Collector")

# in memory storage for candidates
candidates_store = []


# File upload Configuration

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


ALLOWED_EXTENSIONS = {".pdf", ".doc", ".docx"}


class CandidateModel(BaseModel):
    id : int
    full_name : str
    dob : date
    contact_number : str
    contact_address : str
    education_qualification : str
    graduation_year : int
    years_of_experience : float
    skill_set : List[str]
    resume_filename : str 



@app.get("/health", status_code = status.HTTP_200_OK)
def health_check():
    return {"status" : "ok"}



@app.post("/candidates", response_model = CandidateModel, status_code = status.HTTP_201_CREATED)
def create_candidate(
    full_name : str = Form(...),
    dob : date = Form(...),
    contact_number : str = Form(...),
    contact_address: str = Form(...),
    education_qualification : str = Form(...),
    graduation_year : int = Form(...),
    years_of_experience : float = Form(...),
    skill_set : str = Form(...),
    resume : UploadFile = File(...)
):
    
    # Validate uploaded file type
    extens = os.path.splitext(resume.filename)[1].lower()
    if extens not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Invalid filetype. only PDF, DOC, DOCX are allowed"
        )
    
    file_path = os.path.join(UPLOAD_DIR, resume.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(resume.file.read())
    
    skills_list = [s.strip() for s in skill_set.split(",")]

    candidate_id = len(candidates_store) + 1

    candidate = {
        "id" : candidate_id,
        "full_name" : full_name,
        "dob" : dob,
        "contact_number" : contact_number,
        "contact_address" : contact_address,
        "education_qualification" : education_qualification,
        "graduation_year" : graduation_year,
        "years_of_experience" : years_of_experience,
        "skill_set" :skills_list,
        "resume_filename" : resume.filename
    }

    candidates_store.append(candidate)
    return candidate



@app.get("/candidates", response_model = List[CandidateModel])

def list_candidates(

    skill : Optional[str] = None,
    experience : Optional[float] = None ,
    graduation_year : Optional[int] = None

):
    
    result = candidates_store

    if skill:
        result = [
            c for c in result 
            if skill.lower() in [s.lower() for s in c["skill_set"]]
            ]


    if experience is not None:
        result = [
            c for c in result 
            if c["years_of_experience"] >= experience
        ]
    
    if graduation_year is not None:
        result = [
            c for c in result 
            if c["graduation_year"] == graduation_year
        ]
    
    return result



@app.get("/candidates/{candidate_id}", response_model=CandidateModel)
def get_candidate(candidate_id : int):

    for candidate in candidates_store :
        if candidate["id"] == candidate_id :
            return candidate
        
    
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = "Candidate not found"
    )


@app.delete("/candidates/{candidate_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_candidate(candidate_id : int):

    for candidate in candidates_store :
        if candidate["id"] == candidate_id :
            candidates_store.remove(candidate)
            return
    raise HTTPException(
        status_code = status.HTTP_404_NOT_FOUND,
        detail = "Candidate not found"
    )
