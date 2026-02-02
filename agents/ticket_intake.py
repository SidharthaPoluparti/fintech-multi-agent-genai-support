import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"


def classify_ticket(customer_message: str) -> dict:
    """
    Classifies a raw fintech customer support message into structured data.
    """

    prompt = f"""
You are a fintech customer support classification system.

STRICT RULES:
- Output ONLY valid JSON
- No explanations
- Use only allowed issue types

Allowed issue types:
payment_failure,
amount_debited_not_credited,
card_declined,
refund_delay,
wallet_balance_issue,
account_blocked,
unknown

Classify the message below.

Message:
\"\"\"{customer_message}\"\"\"

Output JSON format:
{{
  "issue_type": "...",
  "urgency": "low | medium | high",
  "sentiment": "calm | frustrated | angry",
  "escalate_to_human": true | false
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
            "issue_type": "unknown",
            "urgency": "medium",
            "sentiment": "frustrated",
            "escalate_to_human": True
        }




