import json

from config.llm import get_llm
from graph.state import SocialFlowState
from graph.content_schema import ReviewResult
from tools.content_validator import validate_content

llm = get_llm()

review_llm = llm.with_structured_output(
    ReviewResult,
    method="json_schema"
)

def review_agent(state: SocialFlowState):

    print("\nReview Agent is working...")

    content = state["content"]
    brand = state["brand_data"]

    errors = validate_content(content)

    if errors:
        return {
        "review_passed": False,
        "review_feedback": "\n".join(errors),
        "last_agent": "review"
        }


    prompt = f"""
    You are a strict social media content reviewer
    for Pixlonex.

    Topic: {state["topic"]}
    Objective: {state["objective"]}

    Approved Brand Information:
    {json.dumps(brand)}

    Generated Instagram Content:
    {json.dumps(content)}

    Evaluate the content based on:

    1. Relevance to the topic
    2. Brand consistency
    3. Marketing effectiveness
    4. Clarity and readability
    5. Strength of the call to action
    6. Unsupported claims and invented offers
    7. Misleading or contradictory statements

    Reject content containing:
    - Unverified discounts or free consultations
    - Invented statistics
    - Guaranteed business outcomes
    - Services absent from brand information
    - Misleading statements
    - Do not require statistics unless verified data is provided.
    - Do not require ROI calculations.
    - Do not penalize content for missing numerical evidence.
    - Optional creative improvements are not rejection reasons.
    - Reject only for material quality or factual problems.
    - Approve content scoring 8 or above if no critical issue exists.

    Provide a quality score from 1 to 10.
    Give concise and actionable feedback.
    Keep feedback under 60 words.

    Approve only if there are no critical issues
    and the quality score is at least 8.
    """

    response = review_llm.invoke(prompt)

    return {
        "review_passed": (
            response.approved and response.quality_score >= 8
        ),
        "review_feedback": response.feedback,
        "quality_score": response.quality_score,
        "last_agent": "review"
    }


