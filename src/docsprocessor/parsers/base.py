
from abc import ABC, abstractmethod
from pathlib import Path

from docsprocessor.schemas.document import (
    ParseResult,
    ParseOptions,
)


class DocumentParser(ABC):

    @abstractmethod
    def supports(self, file_type: str) -> bool:
        """Check whether this parser supports the file type."""
        pass

    @abstractmethod
    def parse(
        self,
        file_path: Path,
        options: ParseOptions,
    ) -> ParseResult:
        """Convert a document into the common output schema."""
        pass
