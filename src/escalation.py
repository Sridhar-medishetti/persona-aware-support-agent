def should_escalate(query, retrieved_docs, dissatisfaction_count=0):
    text = query.lower()

    sensitive_keywords = [
        "refund",
        "billing",
        "charged",
        "payment",
        "invoice",
        "legal",
        "delete account",
        "account access"
    ]

    if not retrieved_docs:
        return True, "No relevant knowledge base documents found"

    if any(keyword in text for keyword in sensitive_keywords):
        return True, "Billing, refund, legal, or account-sensitive issue detected"

    if dissatisfaction_count >= 2:
        return True, "User remains dissatisfied after multiple interactions"

    top_score = retrieved_docs[0][1]

    if top_score > 1.5:
        return True, "Low retrieval confidence"

    return False, "No escalation required"