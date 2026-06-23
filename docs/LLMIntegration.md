# Step 7: LLM Integration (OpenRouter + Gemini)

## Objective

Enable natural language understanding and recommendation explainability for the Fashion Assistant.

## Approach

Integrated OpenRouter API with Gemini Flash model to:

1. Extract structured user preferences from natural language queries.
2. Generate human-readable explanations for recommended outfits.

## Intent Extraction

User Query:

"I need a casual outfit for a beach vacation"

Extracted Output:

{
  "gender": null,
  "occasion": "vacation",
  "style": "casual"
}

This structured information is used by downstream recommendation modules.

## Recommendation Explanation

Input Outfit:

- Women Lace-Up Fastening Sneakers
- Women Solid Bright Blue Bonnet Midi Skirt

Generated Explanation:

"This outfit combines comfort and style. The sneakers provide a casual look while the midi skirt adds elegance, making it suitable for casual outings."

## Technologies Used

- OpenRouter API
- Gemini Flash Model
- Python
- OpenAI SDK

## Outcome

Built a conversational AI layer capable of:

- Understanding user fashion requests.
- Converting natural language into structured recommendation inputs.
- Explaining recommendations in human-friendly language.

## Key Learning

Large Language Models can enhance recommendation systems by acting as an intelligent interface between user queries and retrieval-based recommendation pipelines.