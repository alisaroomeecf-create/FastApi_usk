from typing import Optional

from pydantic import BaseModel,Field

class Person(BaseModel):
    name: str=Field(default="Aboba",min_length=3,max_length=20)
    language:list=[]
