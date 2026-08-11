# from google import genai
# from dotenv import load_dotenv
# import os

# load_dotenv()

# client = genai.Client(
    # api_key=os.getenv("GOOGLE_API_KEY")
# )


# def ask_agent(question: str):

    # response = client.models.generate_content(
        # model="gemini-3.5-flash",
        # contents=question
    # )

    # return response.text
    
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def ask_agent(question):

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=question
    )

    return response.text