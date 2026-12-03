from pydantic import BaseModel, EmailStr, Field

class CustomerCreate(BaseModel):
    name: str = Field(min_length=1)
    email: EmailStr
    company: str | None = None


class CustomerResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    company: str | None = None
    is_active: bool = True