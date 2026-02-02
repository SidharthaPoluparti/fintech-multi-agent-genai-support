if __name__ == "__main__":
    sample_response = (
        "We will refund the amount within 24 hours. "
        "Please share your OTP to proceed."
    )

    policy = {
        "forbidden_actions": [
            "promise_refund",
            "give_exact_timeline",
            "ask_for_otp_or_pin"
        ]
    }

    result = review_response(sample_response, policy)
    print(result)
