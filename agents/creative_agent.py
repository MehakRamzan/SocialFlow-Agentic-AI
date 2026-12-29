import json

from config.llm import get_llm
from graph.state import SocialFlowState
from graph.design_schema import CarouselDesign
from tools.decorations import PATTERNS


llm = get_llm()

creative_llm = llm.with_structured_output(
    CarouselDesign,
    method="json_schema"
)


def creative_agent(state: SocialFlowState):

    print("\nCreative Director Agent is working...")

    content = state["content"]
    brand = state["brand_data"]

    prompt = f"""
    You are a professional Creative Director
    working for a premium digital marketing agency.

    Brand:
    {brand["brand_name"]}

    Brand Colors:
    {json.dumps(brand["brand_colors"])}

    Instagram Carousel Content:
    {json.dumps(content["slides"], ensure_ascii=False)}

    Your responsibility is to create professional
    design instructions for all five slides.

    DESIGN REQUIREMENTS:

    - Premium digital agency aesthetic.
    - Strong typography hierarchy.
    - Clean and modern layouts.
    - Consistent brand identity.
    - Generous whitespace.
    - Strong color contrast.
    - Professional visual storytelling.
    - Avoid unnecessary decoration.

    TEMPLATE SELECTION:

    Slide 1: bold_hook
    Slide 2: problem
    Slide 3: solution
    Slide 4: benefits
    Slide 5: cta

    AVAILABLE DECORATIONS:

    {json.dumps(PATTERNS)}

    DECORATION SELECTION GUIDELINES:

    1. waves
    Use for automation, continuous workflows,
    connectivity and smooth processes.

    2. circles
    Use for customer engagement, communication,
    connections and business relationships.

    3. dot_grid
    Use for artificial intelligence, technology,
    data processing and digital systems.

    4. abstract
    Use for creativity, website development,
    branding and digital transformation.

    5. gradient
    Use for innovation, futuristic concepts,
    modern solutions and premium services.

    6. diagonal
    Use for business growth, performance,
    productivity and improvement.

    7. typography
    Use for powerful statements, emotional hooks
    and strong calls to action.

    8. cards
    Use for messaging, automated responses,
    chatbot solutions and completed tasks.

    DECORATION RULES:

    - Analyze the meaning of each slide.
    - Choose a relevant decoration.
    - Avoid repeating the same decoration
      on consecutive slides.
    - Use at least three different decorations
      across the carousel.
    - Maintain visual consistency.
    - Never invent new decoration names.

    HIGHLIGHT RULES:

    - Highlight only 1 to 3 meaningful words.
    - Never highlight the entire heading.
    - Select words that deserve emphasis.
    - Highlight text must be an exact continuous
      phrase from the corresponding heading.
    - Preserve original spelling and capitalization.

    COLOR RULES:

    - Prefer light backgrounds for the first slide.
    - Use purple accents on light backgrounds.
    - Use purple or white accents on dark backgrounds.
    - Use white or yellow accents on purple backgrounds.
    - Maintain readability.

    Return exactly five slide designs in order,
    numbered from 1 to 5.
    """

    response = creative_llm.invoke(prompt)

    return {
        "design_instructions": response.model_dump(),
        "last_agent": "creative"
    }