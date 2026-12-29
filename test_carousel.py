"""Run python test_carousel.py for a local test, or add --ai for a live creative plan."""
import sys
from pathlib import Path
from PIL import Image
from agents.design_agent import design_agent

COPY = [
    ("Your Business Sleeps. AI Doesn't.", "Who answers a booking question when your team has gone home?"),
    ("Every Missed Message Matters", "A customer asks about availability at midnight. By morning, they may have booked elsewhere."),
    ("Meet Your AI Assistant", "A chatbot can answer common questions and share your booking link after hours."),
    ("Less Work. More Opportunities.", "Collect contact details and a short summary so your team knows who to call back."),
    ("Ready to Automate?", "DM Pixlonex the question your customers ask most. Let’s map out your first chatbot reply.")
]
PLAN = [
    ("bold_hook","light","purple","center","waves","AI Doesn't"),
    ("problem","dark","white","left","dot_grid","Missed Message"),
    ("solution","purple","yellow","left","cards","AI Assistant"),
    ("benefits","light","purple","left","diagonal","More Opportunities"),
    ("cta","dark","white","center","typography","Automate")
]


def sample_state():
    slides = [dict(slide_number=i,heading=h,description=d)
              for i,(h,d) in enumerate(COPY,1)]
    plans = [dict(slide_number=i,template=t,background=b,accent_color=c,
                  alignment=a,decoration=p,highlight_text=h)
             for i,(t,b,c,a,p,h) in enumerate(PLAN,1)]
    return {"content":{"slides":slides},"design_instructions":{"slides":plans}}


def main():
    state = sample_state()
    if "--ai" in sys.argv:
        from dotenv import load_dotenv
        load_dotenv()
        from tools.brand_loader import load_brand_data
        from agents.creative_agent import creative_agent
        state["brand_data"] = load_brand_data()
        state.update(creative_agent(state))
    result = design_agent(state)
    paths = result["generated_images"]
    assert len(set(paths)) == 5
    preview = Image.new("RGB",(1410,370),"#E9E7EF")
    for i,path in enumerate(paths):
        with Image.open(path) as im:
            assert im.size == (1080,1350) and im.format == "PNG"
            preview.paste(im.resize((270,338),Image.Resampling.LANCZOS),(10+280*i,16))
        print(path)
    target = Path(paths[0]).parent / "preview.png"
    preview.save(target)
    print("Preview saved to",target)


if __name__ == "__main__":
    main()
