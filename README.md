# Mini Resume Collector API



## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

## Python Version Used

Python 3.10+

(Developed and tested using Python 3.10)

## Installation Steps

1. Clone the repository:

git clone https://github.com/YOUR_USERNAME/miniresume-kasyap-ap.git
cd miniresume-kasyap-ap

2. Create a virtual environment

python -m venv venv

3. Activate the virtual environment

venv\Scripts\activate

4. Install required dependencies
pip install -r requirements.txt

## Steps to run the application 

# Run the FastAPI server using Uvicorn

uvicorn main:app --reload

the application wil strat at :
http://127.0.0.1:8000

# API documentation is available at:
http://127.0.0.1:8000/docs


## Example API request/response 

example 1 : create candidate
POST/candidates

Form Data:

full_name: Kasyap AP

dob: 1997-09-27

contact_number: 9898568956

contact_address: Kochi

education_qualification: B.Tech

graduation_year: 2023

years_of_experience: 2

skill_set: python,django,react

resume: kasyap_resume.pdf

example Response :

{
  "id": 1,
  "full_name": "Kasyap AP",
  "dob": "1997-09-27",
  "contact_number": "9898568956",
  "contact_address": "Kochi",
  "education_qualification": "B.Tech",
  "graduation_year": 2023,
  "years_of_experience": 2.0,
  "skill_set": [
    "python",
    "django",
    "react"
  ],
  "resume_filename": "kasyap_resume.pdf"
}


#example 2 : filter Candidates

GET /candidates?skill=python&experience=2

example response :

[
  {
    "id": 1,
    "full_name": "Kasyap AP",
    "dob": "1997-09-27",
    "contact_number": "9898568956",
    "contact_address": "Kochi",
    "education_qualification": "B.Tech",
    "graduation_year": 2023,
    "years_of_experience": 2.0,
    "skill_set": [
      "python",
      "django",
      "react"
    ],
    "resume_filename": "kasyap_resume.pdf"
  }
]

#Health check

You said:
Assignment Overview 
You are required to build a Mini Resume Collector Application using FastAPI or Django 
The application should: 
• Accept candidate resume details via API 
• Perform input validation 
• Store data in memory (no database required) 
• Expose structured REST endpoints 
Submission Instructions (Important) 
1. Create a new public GitHub repository under your own GitHub account. 
2. Repository name format: miniresume-your-full-name (Example: miniresume-john-doe) 
3. Your project must include: 
a. main.py 
b. requirements.txt 
c. README.md 
4. The FastAPI instance must be named app 
5. You must implement a health check endpoint: GET /health. Response code must follow REST standards 
6. Your README must clearly include: 
a. Python version used 
b. Installation steps 
c. Steps to run the application 
d. Example API request/response 
Git Guidelines 
• Use meaningful commit messages 
• Avoid uploading unnecessary files 
• Ensure the repository is public 
• Ensure the project runs without modification

Evaluation Criteria 
Your submission will be evaluated based on: 
• Functional correctness 
• API structure and validation logic 
• Code clarity and organization 
• Proper project structure 
• Ability to follow instructions precisely

Mini Resume Management API 
Objective 
Build a REST API using FastAPI that allows: 
1. Uploading resumes (PDF/DOC/DOCX) 
2. Storing candidate metadata 
3. Categorizing by technology + experience 
4. Fetching/searching candidates via API 
Core Functional Requirements 
1. Resume Upload 
a. Needs to provide an API to capture following input 
i. 
Full Name 
ii. 
iii. 
DOB 
Contact Number 
iv. Contact Address 
v. Education Qualification. 
vi. Graduation Year 
vii. 
Years of Experience 
viii. 
Skill Set 
ix. Resume file upload 
2. List Candidates 
a. Filter by 
i. 
Skill 
ii. 
iii. 
Experience 
Graduation year 
3. Get Candidate by ID 
4. Delete Candidate


here the all details i have for making a assignment project.I need to make that perfectly and proffesionally, give the all codes and step bt steps for that

ChatGPT said:
Perfect 👌 This is a very good assignment — and since you're aiming to build projects professionally (like your Django + React systems), we’ll implement this cleanly and industry-style using FastAPI.

We will build:

✅ Proper project structure

✅ Input validation using Pydantic

✅ File upload (PDF/DOC/DOCX)

✅ In-memory storage (no DB)

✅ RESTful endpoints

✅ Clean code organization

✅ Professional README

✅ GitHub ready

🚀 Step 1: Create Project Folder
mkdir miniresume-kasyap-ap
cd miniresume-kasyap-ap
(Replace with your full name as required: miniresume-your-full-name)

🚀 Step 2: Create Virtual Environment
python -m venv venv
Activate:

Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate
🚀 Step 3: Install Required Packages
pip install fastapi uvicorn python-multipart
Now freeze dependencies:

pip freeze > requirements.txt
🚀 Step 4: Create Project Structure
Your project must contain:

miniresume-kasyap-ap/
│
├── main.py
├── requirements.txt
├── README.md
🚀 Step 5: Write main.py
This is the complete professional implementation 👇

from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Query
from fastapi.responses import JSONResponse
from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import date
import uuid
import os

app = FastAPI(title="Mini Resume Management API")

# In-memory storage
candidates = {}

# Allowed resume file types
ALLOWED_EXTENSIONS = {".pdf", ".doc", ".docx"}

# =========================
# Pydantic Response Model
# =========================
class CandidateResponse(BaseModel):
    id: str
    full_name: str
    dob: date
    contact_number: str
    contact_address: str
    education_qualification: str
    graduation_year: int
    years_of_experience: float
    skill_set: List[str]


# =========================
# Health Check Endpoint
# =========================
@app.get("/health", status_code=200)
def health_check():
    return {"status": "healthy"}


# =========================
# Upload Resume Endpoint
# =========================
@app.post("/candidates", response_model=CandidateResponse, status_code=201)
async def create_candidate(
    full_name: str = Form(...),
    dob: date = Form(...),
    contact_number: str = Form(..., min_length=10, max_length=15),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(..., ge=1900, le=2100),
    years_of_experience: float = Form(..., ge=0),
    skill_set: str = Form(...),
    resume: UploadFile = File(...)
):
    # Validate file extension
    file_ext = os.path.splitext(resume.filename)[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Invalid file type")

    candidate_id = str(uuid.uuid4())

    candidate_data = {
        "id": candidate_id,
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": [skill.strip() for skill in skill_set.split(",")],
        "resume_filename": resume.filename
    }

    candidates[candidate_id] = candidate_data

    return candidate_data


# =========================
# List & Filter Candidates
# =========================
@app.get("/candidates", response_model=List[CandidateResponse])
def list_candidates(
    skill: Optional[str] = Query(None),
    experience: Optional[float] = Query(None),
    graduation_year: Optional[int] = Query(None)
):
    results = list(candidates.values())

    if skill:
        results = [
            c for c in results
            if skill.lower() in [s.lower() for s in c["skill_set"]]
        ]

    if experience is not None:
        results = [
            c for c in results
            if c["years_of_experience"] >= experience
        ]

    if graduation_year:
        results = [
            c for c in results
            if c["graduation_year"] == graduation_year
        ]

    return results


# =========================
# Get Candidate by ID
# =========================
@app.get("/candidates/{candidate_id}", response_model=CandidateResponse)
def get_candidate(candidate_id: str):
    candidate = candidates.get(candidate_id)

    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    return candidate


# =========================
# Delete Candidate
# =========================
@app.delete("/candidates/{candidate_id}", status_code=204)
def delete_candidate(candidate_id: str):
    if candidate_id not in candidates:
        raise HTTPException(status_code=404, detail="Candidate not found")

    del candidates[candidate_id]
    return JSONResponse(status_code=204, content=None)
🚀 Step 6: Run the Application
uvicorn main:app --reload
Open in browser:

http://127.0.0.1:8000/docs
You’ll see Swagger UI automatically 🎉

🚀 Step 7: Create README.md
Here is a professional README you must copy 👇

README.md
# Mini Resume Management API

## Python Version
Python 3.11

## Installation Steps

1. Clone the repository
```bash
git clone https://github.com/yourusername/miniresume-your-full-name.git
cd miniresume-your-full-name
Create virtual environment

python -m venv venv
Activate virtual environment

Windows:

venv\Scripts\activate
Mac/Linux:

source venv/bin/activate
Install dependencies

pip install -r requirements.txt
Run the Application
uvicorn main:app --reload
Application runs at:

http://127.0.0.1:8000
Swagger Docs:

http://127.0.0.1:8000/docs
Health Check

GET /health
Response:
{
  "status": "ok"
}