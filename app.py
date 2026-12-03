from fastapi import FastAPI
from pydantic import BaseModel
from extractor import extract_invoice

app = FastAPI(title="AI Invoice Extractor", version="1.0.0")


class ExtractRequest(BaseModel):
    raw_text: str


@app.post("/extract")
def extract(req: ExtractRequest):
    return extract_invoice(req.raw_text).model_dump()
