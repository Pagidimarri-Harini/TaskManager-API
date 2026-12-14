from pydantic import BaseModel, Field, ConfigDict, EmailStr

class UserCreate(BaseModel):
    username: str = Field(min_length = 3, max_length=50)
    email: EmailStr = Field(max_length=100)
    password: str = Field(min_length = 8, max_length= 72)

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    email: str

class LoginSchema(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = Field(default=None, max_length=500)
    is_completed: bool = False

class TaskResponse(TaskCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int