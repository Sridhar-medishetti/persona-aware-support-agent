def generate_handoff_summary(persona, query, conversation_history, retrieved_docs, escalation_reason):
    documents_used = []

    for doc, score in retrieved_docs:
        source = doc.metadata.get("source", "Unknown")
        if source not in documents_used:
            documents_used.append(source)

    return {
        "persona": persona,
        "issue_summary": query,
        "conversation_history": conversation_history,
        "retrieved_documents_used": documents_used,
        "actions_already_attempted": [
            "Detected customer persona",
            "Retrieved relevant knowledge base documents",
            "Generated persona-adaptive response",
            "Checked escalation criteria"
        ],
        "escalation_reason": escalation_reason,
        "recommended_next_steps": "Human support representative should review the issue and assist the customer directly."
    }