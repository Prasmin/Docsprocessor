from pathlib import Path
from docsprocessor.parsers.base import DocumentParser


class DoclingParser(DocumentParser):

    def supports(self, file_type: str) -> bool:
        return file_type in {
            "application/pdf",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        }

    def parse(self, file_path, options):
        # Docling-specific implementation
        # Convert Docling output into ParseResult
        ...
