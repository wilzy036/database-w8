from pydantic import BaseModel, EmailStr
from typing import List, Optional

class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

class CourseRead(CourseBase):
    id: int
    students: List['StudentReadSimple'] = []

    class Config:
        orm_mode = True

class StudentBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None

class StudentRead(StudentBase):
    id: int
    courses: List[CourseRead] = []

    class Config:
        orm_mode = True

class StudentReadSimple(BaseModel):
    id: int
    first_name: str
    last_name: str

    class Config:
        orm_mode = True

# resolve forward refs
CourseRead.update_forward_refs()
