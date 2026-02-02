import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def generate_response(customer_message: str, ticket: dict, policy: dict) -> str:
    """
    Generates a policy-compliant customer support response.
    """

    prompt = f"""
You are a fintech customer support executive.

Follow these STRICT RULES:
- Follow allowed actions only
- NEVER do forbidden actions
- Maintain the specified tone
- Do NOT promise refunds or timelines
- Do NOT ask for OTP, PIN, or passwords

Tone to use:
{policy["tone"]}

Allowed actions:
{policy["allowed_actions"]}

Forbidden actions:
{policy["forbidden_actions"]}

Required questions (ask only these if needed):
{policy["required_questions"]}

Customer message:
\"\"\"{customer_message}\"\"\"

Write a clear, calm, professional response.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["response"]






