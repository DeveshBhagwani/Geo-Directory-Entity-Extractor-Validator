import json
import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_business_info(about_text: str):

    prompt = f"""
Extract structured information from the business description.

Return ONLY valid JSON in this format:

{{
 "founder_names": [string],
 "year_founded": integer,
 "core_services": [string]
}}

Business Description:
{about_text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {"role": "system", "content": "You extract structured data from text."},
            {"role": "user", "content": prompt}
        ]
    )

    content = response.choices[0].message.content

    try:
        content = content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except json.JSONDecodeError:
        return None