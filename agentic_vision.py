import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env file
load_dotenv()

# Get API key from environment
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables. Please add it to your .env file.")

# Initialize the client with the API key
client = genai.Client(api_key=api_key)
image = types.Part.from_uri(
    #file_uri="https://goo.gle/instrument-img",
    file_uri="https://cdn.pixabay.com/photo/2023/06/13/13/12/impossible-shape-8060935_1280.jpg",
    mime_type="image/jpeg",
)

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[
        image,
        "explain anything wrong with this image",
    ],
    config=types.GenerateContentConfig(
        tools=[types.Tool(code_execution=types.ToolCodeExecution)],
    ),
)

print(response.text)
