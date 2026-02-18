import base64
import cv2
from openai import OpenAI
from dotenv import load_dotenv
from memory import get_recent_summaries
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def image_to_base64(image):
    _, buffer = cv2.imencode(".jpg", image)
    return base64.b64encode(buffer).decode("utf-8")

def summarize_image(image):
    b64 = image_to_base64(image)

    recent_events = get_recent_summaries(10)
    history_text = "\n".join(recent_events) if recent_events else "None"

    prompt = f"""
You are an AI monitoring a room from periodic camera frames taken seconds apart.

Recent events:
{history_text}

Task:
Log a short event summary describing what changed or is happening now.

Instructions:
- Describe only meaningful activity
- Focus on people, movement, and interactions
- Ignore static scenes and lighting changes
- Keep under 15 words
- Present tense
- No speculation

Assume frames are sequential moments in time.
Focus on detecting changes from previous events.

If nothing meaningful changed, respond exactly:
No significant activity
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": prompt},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{b64}"
                }
            ]
        }]
    )

    return response.output_text.strip()