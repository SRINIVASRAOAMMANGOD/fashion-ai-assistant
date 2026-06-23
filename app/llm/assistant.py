from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()


class FashionAssistant:

    def __init__(self):

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")
        )

    def extract_intent(self, query):

        prompt = f"""
Extract fashion preferences from the query.

Return JSON only.

Fields:
- gender
- occasion
- style

Query:
{query}
"""

        response = self.client.chat.completions.create(
            model=os.getenv(
                "OPENROUTER_MODEL",
                "google/gemini-2.5-flash"
            ),
            max_tokens=100,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    def generate_explanation(self, outfit):

        prompt = f"""
Explain why this outfit is a good recommendation.

Outfit:
{outfit}

Keep answer under 3 sentences.
"""

        response = self.client.chat.completions.create(
            model=os.getenv(
                "OPENROUTER_MODEL",
                "google/gemini-2.5-flash"
            ),
            max_tokens=150,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content