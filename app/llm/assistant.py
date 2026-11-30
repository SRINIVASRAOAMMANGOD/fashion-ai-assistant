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
Extract the user's explicitly stated fashion intent.

Return valid JSON only.

Rules:
- If gender is not explicitly mentioned, return null.
- If age is not explicitly mentioned, return null.
- Do not infer gender, age, region, culture, color, budget, or style.
- Keep regional or cultural style separate from general style. For example,
  "a wedding in Europe" means region_style "European-inspired"; do not
  silently map it to ethnic, Indian, or western clothing.
- Map the occasion to one of the supported values only when the user's intent
  reasonably matches it. Otherwise return null.
- Preserve explicit style, regional, color, and other clothing requirements.
- Put additional explicit requirements not covered by another field in
  style_preferences as short phrases. Do not repeat occasion, gender, age, or
  generic context such as "wedding guest" there. Return an empty list when
  there are no additional clothing requirements.
- max_budget_inr must be a number in INR when an explicit budget is provided;
  otherwise return null.
- Return all keys in the schema, even when their value is null or an empty list.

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
    "style": null,
    "region_style": null,
    "colors": [],
    "max_budget_inr": null,
    "style_preferences": []
}}

Input:
Need a smart casual outfit for a 30 year old woman

Output:
{{
    "gender": "female",
    "age": 30,
    "occasion": "casual",
    "style": "smart casual",
    "region_style": null,
    "colors": [],
    "max_budget_inr": null,
    "style_preferences": []
}}

Input:
I need a European-inspired wedding guest outfit under 7000 rupees, in navy

Output:
{{
    "gender": null,
    "age": null,
    "occasion": "wedding",
    "style": null,
    "region_style": "European-inspired",
    "colors": ["navy"],
    "max_budget_inr": 7000,
    "style_preferences": []
}}

Fields:
- gender
- age
- occasion
- style
- region_style
- colors
- max_budget_inr
- style_preferences

Query:
{query}
"""

        response = self.client.chat.completions.create(
            model=os.getenv(
                "OPENROUTER_MODEL",
                "google/gemini-2.5-flash"
            ),
            max_tokens=220,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response.choices[0].message.content

        if content is None:
            raise ValueError("The language model returned an empty intent response.")

        content = content.replace("```json", "").replace("```", "").strip()
        intent = json.loads(content)

        if not isinstance(intent, dict):
            raise ValueError("The language model returned an invalid intent response.")

        intent.setdefault("gender", None)
        intent.setdefault("age", None)
        intent.setdefault("occasion", None)
        intent.setdefault("style", None)
        intent.setdefault("region_style", None)
        intent.setdefault("colors", [])
        intent.setdefault("max_budget_inr", None)
        intent.setdefault("style_preferences", [])
        return intent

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

    def generate_inspiration(self, query, intent=None):
        prompt = f"""
You are a fashion stylist. The available product catalogue did not contain
an outfit that met every explicit requirement in this request.

User request:
{query}

Extracted intent:
{json.dumps(intent or {}, ensure_ascii=False)}

Give a brief, useful outfit idea for inspiration only. Do not name brands,
retailers, specific products, prices, or claim that anything is in stock.
Use generic garment descriptions, and do not replace a requested regional,
cultural, or other explicit style with a different one. If the request is
ambiguous, state that briefly and ask one focused follow-up question.
Keep the answer to 3-5 sentences.
"""

        response = self.client.chat.completions.create(
            model=os.getenv(
                "OPENROUTER_MODEL",
                "google/gemini-2.5-flash"
            ),
            max_tokens=220,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response.choices[0].message.content
        if content is None:
            raise ValueError("The language model returned an empty inspiration response.")
        return content.strip()