import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash-lite")


def generate_ai_insights(df, summary):

    prompt = f"""
    You are a professional data analyst.

    Analyze the dataset and provide:

    1. Key insights
    2. Important trends
    3. Business observations
    4. Storytelling summary
    5. Actionable recommendations

    Dataset Summary:
    {summary}

    Sample Data:
    {df.head().to_string()}
    """

    response = model.generate_content(prompt)

    return response.text