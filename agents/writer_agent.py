from config.llm import get_llm
from graph.state import SocialFlowState
from graph.content_schema import CarouselContent

llm = get_llm()

structured_llm = llm.with_structured_output(
    CarouselContent,
    method="json_schema"
)


def writer_agent(state: SocialFlowState):

    print("\nContent Writer Agent is working...")

    topic = state["topic"]
    research = state["research"]
    brand = state["brand_data"]
    tone = state["tone"]
    objective = state["objective"]

    prompt = f"""
    You are a professional Instagram copywriter
    working for {brand["brand_name"]}.

    Create a compelling Instagram carousel.

    Topic: {topic}
    Tone: {tone}
    Objective: {objective}

    Brand Voice:
    {brand["brand_voice"]}

    Content Rules:
    {brand["content_rules"]}

    Research Brief:
    {research}

    Create exactly 5 slides:

    Slide 1: Attention-grabbing hook
    Slide 2: Customer pain point
    Slide 3: Introduce the solution
    Slide 4: Practical business benefits
    Slide 5: Strong call to action for Pixlonex

    Requirements:
    - Number slides from 1 to 5.
    - Maximum 8 words per heading.
    - Maximum 20 words per description.
    - Write specific and engaging content.
    - Avoid generic marketing phrases.
    - Do not invent statistics or results.
    - Write a separate Instagram caption.
    - Provide exactly 5 relevant hashtags.
    """

    if state.get("review_feedback") and state.get("content"):

        print("\nRevising previously generated content...")

        prompt += f"""

        REVISION TASK:

        Previous Content:
        {state["content"]}

        Reviewer Feedback:
        {state["review_feedback"]}

        Instructions:
        - Correct every issue identified by the reviewer.
        - Preserve sections that are already correct.
        - Keep descriptions under 18 words.
        - Remove all hashtags from the caption.
        - Keep hashtags in the separate hashtags list.
        - Do not introduce new unsupported claims.
        """

    if state.get("human_feedback"):

        print("\nApplying human feedback...")

        prompt += f"""

        HUMAN REVISION REQUEST:

        Previous Content:
        {state.get("content")}

        Human Feedback:
        {state["human_feedback"]}

        Instructions:
        - Apply the requested changes.
        - Keep the original topic relevant.
        - Preserve all brand guidelines.
        - Keep the required carousel structure.
        - Do not invent facts or business offers.
        """
    
    response = structured_llm.invoke(prompt)

    return {
        "content": response.model_dump(),
        "last_agent": "writer"
    }