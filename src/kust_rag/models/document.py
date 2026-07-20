from pydantic import BaseModel, Field


class DocumentSection(BaseModel):
    """
    Represents a logical section extracted from a university document.

    Examples:
        - Section 9 (University Act)
        - Rule 12.4 (Semester Rules)
        - Statute VIII (Statutes)
    """
    document_name: str
    number: str = Field(description="Section or rule identifier.")
    title: str = Field(description="Title of the section.")
    text: str = Field(description="Section content.")
    page_start: int = Field(description="Starting page number.")
    page_end: int = Field(description="Ending page number.")


class Document(BaseModel):
    """
    Represents a parsed university document.
    """

    id: str = Field(description="Unique internal document identifier.")
    name: str = Field(description="Human-readable document name.")
    source_file: str = Field(description="Original PDF filename.")
    version: str = Field(description="Document version.")
    sections: list[DocumentSection] = Field(
        default_factory=list,
        description="Logical sections extracted from the document.",
    )