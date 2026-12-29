from config.llm import get_llm
from time import perf_counter
import os

llm = get_llm()

print("Provider:", os.getenv("LLM_PROVIDER"))
print("Active Model:", getattr(llm, "model_name", None))
print("API URL:", getattr(llm, "openai_api_base", None))

start = perf_counter()

response = llm.invoke(
    """
    You are a professional Instagram marketing strategist
    working for Pixlonex.

    Write exactly 3 creative Instagram hooks
    about AI chatbots for small businesses.

    Requirements:
    - Maximum 8 words per hook.
    - Avoid generic marketing phrases.
    - Focus on real customer problems.
    - Return only the hooks.
    """
)

end = perf_counter()

print("\nGenerated Response:\n")
print(response.content)
print("Response Model:", response.response_metadata.get("model_name"))
print(f"\nExecution Time: {end - start:.2f} seconds")