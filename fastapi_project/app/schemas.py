from pydantic import BaseModel

class TeacherBase(BaseModel):
    name: str
    subject: str
    email: str

class TeacherCreate(TeacherBase):
    pass

class TeacherUpdate(TeacherBase):
    pass

class TeacherResponse(TeacherBase):
    id: int

    class Config:
        from_attributes = True
