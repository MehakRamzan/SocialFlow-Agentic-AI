from pydantic import BaseModel, Field


class Slide(BaseModel):
    slide_number: int
    heading: str
    description: str


class CarouselContent(BaseModel):
    slides: list[Slide] = Field(min_length=5, max_length=5)
    caption: str
    hashtags: list[str] = Field(min_length=5, max_length=5)


class ReviewResult(BaseModel):
    approved: bool
    feedback: str
    quality_score: int = Field(ge=1, le=10)