if __name__ == "__main__":
    customer_msg = "Money debited but payment failed. I am very angry."

    ticket = {
        "issue_type": "payment_failure",
        "urgency": "high",
        "sentiment": "angry",
        "escalate_to_human": True
    }

    policy = {
        "allowed_actions": [
            "apologize",
            "acknowledge_issue",
            "request_transaction_id",
            "explain_possible_reasons",
            "inform_human_escalation"
        ],
        "forbidden_actions": [
            "promise_refund",
            "give_exact_timeline",
            "ask_for_otp_or_pin"
        ],
        "required_questions": ["transaction_id"],
        "tone": "reassuring"
    }

    reply = generate_response(customer_msg, ticket, policy)
    print(reply)
