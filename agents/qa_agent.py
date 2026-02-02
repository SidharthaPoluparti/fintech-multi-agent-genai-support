import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def review_response(response_text: str, policy: dict) -> dict:
    """
    Reviews a customer support response for policy violations.
    """

    prompt = f"""
You are a fintech compliance auditor.

STRICT RULES:
- Output ONLY valid JSON
- No explanations
- Be extremely strict

Forbidden actions:
{policy["forbidden_actions"]}

Review the response below and detect violations.

Response:
\"\"\"{response_text}\"\"\"

Output JSON format:
{{
  "is_safe": true | false,
  "violations": [],
  "requires_human": true | false
}}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    raw_output = response.json()["response"]

    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {
            "is_safe": False,
            "violations": ["invalid_json"],
            "requires_human": True
        }








