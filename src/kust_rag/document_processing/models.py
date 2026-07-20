from pydantic import BaseModel, Field


class ParsedPage(BaseModel):
    """
    Represents the extracted text of a single PDF page
    after parsing but before cleaning.
    """

    page_number: int = Field(
        description="1-based page number in the source PDF."
    )

    text: str = Field(
        description="Raw text extracted from the page."
    )