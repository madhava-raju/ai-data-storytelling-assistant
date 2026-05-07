import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash-lite")


def chat_with_data(df, user_question):

    prompt = f"""
    You are an AI Data Analyst.

    Dataset Preview:

    {df.head(20).to_string()}

    Columns:
    {df.columns.tolist()}

    User Question:
    {user_question}

    Answer professionally.
    """

    response = model.generate_content(prompt)

    return response.text