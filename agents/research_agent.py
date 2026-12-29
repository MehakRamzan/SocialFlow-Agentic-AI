from config.llm import get_llm
from graph.state import SocialFlowState

llm = get_llm()

def research_agent(state: SocialFlowState):

    topic = state["topic"]
    brand = state["brand_data"]
    objective = state["objective"]

    print("\nResearch Agent is working...")

    prompt = f"""
    You are a marketing research specialist for {brand["brand_name"]}.

    Your task is to prepare a concise research brief
    for an Instagram content writer.

    Topic: {topic}
    Business: {brand["description"]}
    Services: {brand["services"]}
    Target Audience: {brand["target_audience"]}
    Target Markets: {brand["target_markets"]}
    Marketing Objective: {objective}

    Identify:
    1. Target audience pain points
    2. Relevant business solutions
    3. Three key marketing points
    4. A recommended content angle

    Rules:
    - Do not invent statistics.
    - Do not invent company achievements.
    - Do not write the final Instagram post.
    - Keep the research brief under 150 words.
    - Use simple and practical language.
    - Do not include hashtags inside the caption.
    - Each hashtag must start with #.
    - Never include placeholder text or imaginary links.
    - Slide 5 must explicitly encourage users to DM Pixlonex.
    - Avoid phrases like "Unlock the Power" and "Transform Your Business".
    - Focus on one concrete customer problem throughout the carousel.
    """

    response = llm.invoke(prompt)

    return {
        "research": response.content,
        "last_agent": "research"
    }