# engine.py
from google import genai
import json

client = genai.Client(api_key="AIzaSyCTZeN_c89H25hBPfKUn9KYTANbuvsZSO0")

def extract_text_from_image(image_path: str):
    # Either upload...
    up = client.files.upload(file=image_path)  # simple Files API upload
    # ...or skip upload and send bytes as a part (works too):
    # with open(image_path, "rb") as f:
    #     img_part = genai.types.Part.from_bytes(f.read(), mime_type="image/png")

    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[up, "Extract all legible text. Return ONLY JSON: {\"text\":\"...\"}"],
        config={"response_mime_type": "application/json"}  # forces JSON
    )

    try:
        data = json.loads(resp.text)
        return {"Status": True, "text": data.get("text", "")}
    except json.JSONDecodeError:
        return {"Status": False, "Message": "Error parsing the JSON response"}
