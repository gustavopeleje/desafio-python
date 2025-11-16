from pydantic import BaseModel, Field
from datetime import date
from typing import Optional, List

class DocumentoCreate(BaseModel):
    titulo: str = Field(..., max_length=50)
    autor: str = Field(..., max_length=50)
    conteudo: str = Field(..., max_length=200)
    data: date
    latitude: str = Field(..., max_length=20)
    longitude: str = Field(..., max_length=20)


class DocumentoOut(BaseModel):
    titulo: str
    autor: str
    conteudo: str
    data: date

