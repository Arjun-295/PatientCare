from pydantic import BaseModel

class Payload(BaseModel):
    token: str

