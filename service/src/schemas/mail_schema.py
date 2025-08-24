from pydantic import (
    EmailStr,
    BaseModel,
    Field
)


class MailTemplate(BaseModel):
    message_receiver: EmailStr = Field(max_length = 100)
    subject: str = Field(max_length = 255)
    body: str = Field(max_length = 1000)