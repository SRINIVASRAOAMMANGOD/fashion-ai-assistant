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
Extract fashion preferences.

Return valid JSON only.

Rules:
- If gender is not explicitly mentioned, return null.
- If age is not explicitly mentioned, return null.
- Do not assume gender.
- Do not assume age.
- If style is not explicitly mentioned, return null.
- Map user occasions to the closest fashion occasion.

Available occasions:
casual
party
office
festive
wedding
sports
vacation
winter

Examples:
beach -> vacation
beach vacation -> vacation
interview -> office
office meeting -> office
gym -> sports
workout -> sports
college -> casual
daily wear -> casual
birthday party -> party

Input:
Suggest an outfit for a 22 year old male for a dinner date

Output:
{{
    "gender": "male",
    "age": 22,
    "occasion": "party",
    "style": null
}}

Input:
Need a smart casual outfit for a 30 year old woman

Output:
{{
    "gender": "female",
    "age": 30,
    "occasion": "casual",
    "style": "smart casual"
}}

Fields:
- gender
- age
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

        content = response.choices[0].message.content

        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

        return json.loads(content)

    def generate_explanation(
        self,
        outfit,
        intent=None
    ):

        prompt = f"""
You are a fashion stylist.

User Intent:
{intent}

Recommended Outfit:
{outfit}

Explain:
1. Why the outfit matches the occasion.
2. Why the outfit matches the style preference.
3. Why the outfit is suitable for the user.

Keep the response under 3 sentences.
Do not mention information that is not present in the outfit.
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