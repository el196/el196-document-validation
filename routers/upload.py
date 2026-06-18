
from fastapi import APIRouter,UploadFile,File,Form
from services.extract_text import extract_text,extract_year,extract_standard

router=APIRouter()

@router.post("/validate")
async def validate_document(
    file:UploadFile=File(...),
    document_year:int=Form(...),
    standard_number:str=Form(...)
):
    text=extract_text(file)
    year=extract_year(text)
    std=extract_standard(text)
    return {
      "success":True,
      "data":{
        "uploaded_year":document_year,
        "extracted_year":year,
        "uploaded_standard":standard_number,
        "extracted_standard":std,
        "year_match":document_year==year,
        "standard_match":str(standard_number)==str(std),
        "status":"Valid" if (document_year==year and str(standard_number)==str(std)) else "Invalid"
      }
    }
