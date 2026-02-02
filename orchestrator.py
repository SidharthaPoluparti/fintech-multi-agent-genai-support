from agents.ticket_intake import classify_ticket
from agents.policy_context import apply_policy
from agents.resolution_agent import generate_response
from agents.qa_agent import review_response


def handle_customer_ticket(customer_message: str) -> dict:
    """
    End-to-end handling of a fintech customer support ticket.
    """

    # 1. Ticket intake
    ticket = classify_ticket(customer_message)

    # 2. Apply company policy
    policy = apply_policy(ticket)

    # 3. Generate response
    response_text = generate_response(
        customer_message=customer_message,
        ticket=ticket,
        policy=policy
    )

    # 4. QA / Risk check
    qa_result = review_response(response_text, policy)

    # 5. Final decision
    if qa_result["is_safe"]:
        return {
            "status": "auto_resolved",
            "response": response_text,
            "ticket": ticket
        }

    return {
        "status": "escalated_to_human",
        "response": None,
        "reason": qa_result["violations"],
        "ticket": ticket
    }




if __name__ == "__main__":
    customer_msg = (
        "Money debited but payment failed. "
        "This is the third time and I am extremely angry."
    )

    result = handle_customer_ticket(customer_msg)

    print("\nFINAL SYSTEM OUTPUT:\n")
    print(result)
