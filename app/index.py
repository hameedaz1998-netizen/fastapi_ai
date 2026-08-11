from fastapi import FastAPI
from google import genai
import os

app = FastAPI()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/chat")
def chat(question: str):

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=question
    )

    return {
        "answer": response.text
    }