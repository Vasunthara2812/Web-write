import google.generativeai as genai
import json

api_key = "AIzaSyCTZeN_c89H25hBPfKUn9KYTANbuvsZSO0"
genai.configure(api_key=api_key)

# Ensure RAG store exists
try:
    genai.create_rag_store(name="default_rag_store", display_name="My RAG Store")
except Exception:
    # Ignore if it already exists
    pass

def extract_text_from_image(image_path):
    myfile = genai.upload_file(
        image_path,
        display_name="uploaded_image",
        mime_type="image/png",
        rag_store_name="default_rag_store"
    )

    model = genai.GenerativeModel("gemini-2.5-pro")
    result = model.generate_content(
        [myfile, "\n\n", "Extract text from this image and return a JSON with a 'text' field."]
    )

    response_text = result.text

    if "```json" in response_text:
        cleaned_response = response_text.split("```json")[1].split("```")[0].strip()
    else:
        cleaned_response = response_text.strip()

    try:
        parsed_json = json.loads(cleaned_response)
        return {"Status": True, "text": parsed_json.get("text", "")}
    except json.JSONDecodeError:
        return {"Status": False, "Message": "Error parsing the JSON response"}
