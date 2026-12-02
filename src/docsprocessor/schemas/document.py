
from pydantic import BaseModel
from typing import Any


class ParseOptions(BaseModel):
    extract_tables: bool = True
    extract_images: bool = True
    perform_ocr: bool = True


class DocumentPage(BaseModel):
    page_number: int
    text: str = ""


class DocumentTable(BaseModel):
    page_number: int | None = None
    data: list[list[Any]] = []


class ParseResult(BaseModel):
    text: str
    markdown: str
    pages: list[DocumentPage] = []
    tables: list[DocumentTable] = []
    metadata: dict[str, Any] = {}
    parser_name: str
    parser_version: str | None = None
