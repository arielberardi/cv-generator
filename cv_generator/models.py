from typing import Optional
from pydantic import BaseModel, EmailStr


class Profile(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    github: Optional[str] = None
    linkedin: str
    address: str


class Experience(BaseModel):
    position: str
    company: str
    description: Optional[str] = None
    location: Optional[str] = None
    start_date: str
    end_date: str


class Skill(BaseModel):
    name: str
    type: Optional[str] = None


class Course(BaseModel):
    name: str
    institution: str
    certificate_url: Optional[str] = None
    completed_at: Optional[str] = None


class Resume(BaseModel):
    name: str
    summary: str
    skills: Optional[list[str]] = []
    experiences: Optional[list[str]] = []
    courses: Optional[list[str]] = []


class Config(BaseModel):
    profile: Profile
    experiences: dict[str, Experience]
    skills: dict[str, Skill]
    courses: dict[str, Course]
    resumes: list[Resume]


class PDFData(BaseModel):
    profile: Profile
    summary: str
    experiences: list[Experience]
    skills: list[Skill]
    courses: list[Course]
