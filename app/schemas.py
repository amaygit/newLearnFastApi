from pydantic import BaseModel

class PostCreates(BaseModel):
    title:str
    content:str

class PostReturn(BaseModel):
    title:str
    content:str