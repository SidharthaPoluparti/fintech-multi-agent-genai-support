if __name__ == "__main__":
    sample_ticket = {
        "issue_type": "payment_failure",
        "urgency": "high",
        "sentiment": "angry",
        "escalate_to_human": True
    }

    policy = apply_policy(sample_ticket)
    print(policy)