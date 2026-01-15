from ninja import Schema

class CourseSchema(Schema):
    id: int
    title: str
    description: str

class CourseCreateSchema(Schema):
    title: str
    description: str

class CourseResponseSchema(Schema):
    id: int
    title: str
    description: str
    instructor: str

class RegisterSchema(Schema):
    username: str
    password: str
    role: str = "mahasiswa"


class LoginSchema(Schema):
    username: str
    password: str


class TokenResponseSchema(Schema):
    access_token: str
    token_type: str = "bearer"