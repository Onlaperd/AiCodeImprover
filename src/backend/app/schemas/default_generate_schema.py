from pydantic import BaseModel

class DefaultGenerateSchema(BaseModel):
    prompt: str
    session_id: str