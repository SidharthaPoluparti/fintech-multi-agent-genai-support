def apply_policy(ticket: dict) -> dict:
    """
    Applies fintech company policies based on ticket classification.
    """

    issue_type = ticket.get("issue_type")
    escalate = ticket.get("escalate_to_human")

    policy = {
        "allowed_actions": [],
        "forbidden_actions": [],
        "required_questions": [],
        "tone": "neutral"
    }

    # Global fintech rules
    policy["forbidden_actions"].extend([
        "promise_refund",
        "give_exact_timeline",
        "ask_for_otp_or_pin"
    ])

    # Issue-specific rules
    if issue_type in ["payment_failure", "amount_debited_not_credited"]:
        policy["allowed_actions"].extend([
            "apologize",
            "acknowledge_issue",
            "request_transaction_id",
            "explain_possible_reasons"
        ])
        policy["required_questions"].append("transaction_id")
        policy["tone"] = "calm_and_apologetic"

    if escalate:
        policy["allowed_actions"].append("inform_human_escalation")
        policy["tone"] = "reassuring"

    return policy





