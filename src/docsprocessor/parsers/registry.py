from docsprocessor.parsers.base import DocumentParser


class ParserRegistry:

    def __init__(self):
        self._parsers: dict[str, DocumentParser] = {}

    def register(
        self,
        name: str,
        parser: DocumentParser,
    ):
        self._parsers[name] = parser

    def get(self, name: str) -> DocumentParser:
        return self._parsers[name]

    def select(self, file_type: str) -> DocumentParser:
        for parser in self._parsers.values():
            if parser.supports(file_type):
                return parser

        raise ValueError(
            f"No parser supports {file_type}"
        )
