# main.py
from typing import List
from fastapi import FastAPI, APIRouter, Request
from pydantic import BaseModel, field_validator
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from typing import Optional

app = FastAPI()
router = APIRouter(prefix="/transformation", tags=["transform"])


# request model
class TransformRequest(BaseModel):
    text: str
    language: Optional[str] = None
    @field_validator("text", mode="before")
    def validate_text_not_number(cls, value):
        # Check if text is purely numeric (int or float-like)
         # Ensure value is a string
        if not isinstance(value, str):
            raise ValueError("Text must be a string.")

        # If text is empty, allow it
        if value.strip() is not None:
            return value
        
# response model
class TransformResponse(BaseModel):
    tokens: List[str] = []
    count: int = 0
    has_numbers: bool = False
    

@router.post("/")
async def transform_text(payload: TransformRequest):
    #valudate the text and retun respone with default values
    if payload.text.strip().isdigit():
        raise ValueError("Text cannot be a number.")
    
    tokens_lower = []
    has_numbers = False

    for token in payload.text.split():
        # lowercase + collect tokens
        lower_token = token.lower()
        tokens_lower.append(lower_token)

        # stop number checking early
        if not has_numbers and any(c.isdigit() for c in token):
            has_numbers = True

    return TransformResponse(tokens=tokens_lower, count=len(tokens_lower), has_numbers=has_numbers)

# generic exception handler
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
    status_code=500,
    content={
    "error": "Internal server error",
    "message": str(exc)
    },
)

# validator exception handler
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = exc.errors()

    for error in errors:
        # Case 1: text field is missing
        if error["loc"][-1] == "text" and error["type"] == "missing":
            return JSONResponse(
                status_code=400,
                content={"error": "The 'text' field is required in the request body."}
            )
        # Case 2: text field failed validation (validator error)
        if error["loc"][-1] == "text" and error["type"] == "value_error":
            # Use the validator's message
            return JSONResponse(
                status_code=400,
                content={"error": error["msg"]}
            )

    # Default for other validation errors
    return JSONResponse(
        status_code=422,
        content={"detail": errors}
    )

    # Default response for other validation errors
    return JSONResponse(
        status_code=422,
        content={"detail": errors},
    )

app.include_router(router)
