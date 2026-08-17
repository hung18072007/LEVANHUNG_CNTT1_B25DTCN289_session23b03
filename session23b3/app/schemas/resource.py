from pydantic import BaseModel

class ResourceCreateSchema(BaseModel):
    title: str
    description: str
    url: str
    is_published: bool = False
