from agents.creative_agent import creative_agent
from tools.brand_loader import load_brand_data
from pprint import pprint
from time import perf_counter


test_state = {
    "brand_data": load_brand_data(),

    "content": {
        "slides": [
            {
                "slide_number": 1,
                "heading": "Your Business Sleeps. AI Doesn't.",
                "description": "Stay available even after business hours."
            },
            {
                "slide_number": 2,
                "heading": "Every Missed Message Matters",
                "description": "Slow responses can cost potential leads."
            },
            {
                "slide_number": 3,
                "heading": "Meet Your AI Assistant",
                "description": "Automate customer conversations around the clock."
            },
            {
                "slide_number": 4,
                "heading": "Less Work. More Opportunities.",
                "description": "Capture leads and automate repetitive tasks."
            },
            {
                "slide_number": 5,
                "heading": "Ready to Automate?",
                "description": "DM Pixlonex to explore your options."
            }
        ]
    }
}


start = perf_counter()

result = creative_agent(test_state)

end = perf_counter()

pprint(result["design_instructions"])

print(f"\nExecution Time: {end - start:.2f} seconds")