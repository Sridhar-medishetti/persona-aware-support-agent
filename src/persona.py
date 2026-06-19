def detect_persona(message: str) -> str:
    text = message.lower()

    technical_keywords = [
        "api",
        "token",
        "endpoint",
        "logs",
        "configuration",
        "authentication",
        "server",
        "request",
        "response",
        "error code"
    ]

    frustrated_keywords = [
        "not working",
        "frustrated",
        "angry",
        "nothing works",
        "tried everything",
        "urgent",
        "terrible",
        "fed up"
    ]

    business_keywords = [
        "business impact",
        "operations",
        "revenue",
        "customer impact",
        "deadline",
        "sla",
        "resolution time"
    ]

    if any(word in text for word in technical_keywords):
        return "Technical Expert"

    if any(word in text for word in frustrated_keywords):
        return "Frustrated User"

    if any(word in text for word in business_keywords):
        return "Business Executive"

    return "Frustrated User"