from typing import TypedDict, NotRequired


class SocialFlowState(TypedDict):
    topic: str
    content_type: str
    tone: str
    objective: str
    brand_data: dict
    research: NotRequired[str]
    content: NotRequired[dict]
    design_instructions: NotRequired[dict]
    review_feedback: NotRequired[str]
    review_passed: NotRequired[bool]
    quality_score: NotRequired[int | None]
    next_agent: NotRequired[str]
    last_agent: NotRequired[str]
    revision_count: int
    approval_status: NotRequired[str]
    human_feedback: NotRequired[str]
    human_revision_count: NotRequired[int]
    generated_images: NotRequired[list[str]]
    published: bool
    approval_digest: NotRequired[str]
    export_path: NotRequired[str]
