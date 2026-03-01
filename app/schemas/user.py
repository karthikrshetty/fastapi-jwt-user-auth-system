from pydantic import BaseModel, EmailStr, ConfigDict


class UserRead(BaseModel):
    id: str
    email: EmailStr
    username: str
    role: str

    model_config = ConfigDict(from_attributes=True)