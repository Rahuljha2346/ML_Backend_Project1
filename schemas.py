
from pydantic import BaseModel
from typing import List

class ResumeRequest(BaseModel):

    name:str
    resume_text:str
    job_description:str


class ResumeResponse(BaseModel):

    name:str
    match_score:float
    skills_found:List[str]
