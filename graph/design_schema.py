from pydantic import BaseModel, Field
from typing import Literal
from tools.decorations import Decoration


class SlideDesign(BaseModel):

    slide_number: int = Field(ge=1, le=5)

    template: Literal[
        "bold_hook",
        "problem",
        "solution",
        "benefits",
        "cta"
    ]

    background: Literal[
        "dark",
        "light",
        "purple"
    ]

    accent_color: Literal[
        "purple",
        "yellow",
        "white"
    ]

    alignment: Literal[
        "left",
        "center"
    ]

    highlight_text: str

    decoration: Decoration


class CarouselDesign(BaseModel):

    design_theme: str

    slides: list[SlideDesign] = Field(
        min_length=5,
        max_length=5
    )