from fastapi import APIRouter
from pydantic import BaseModel
from core.parser import parse_natural_text

router = APIRouter()

class TextInput(BaseModel):
    text: str

@router.post("/parse-text")
async def parse_text(input: TextInput):
    parsed = parse_natural_text(input.text)
    return {
        "success": True,
        "data": parsed
    }
