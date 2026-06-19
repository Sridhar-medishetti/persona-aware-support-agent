import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def fallback_response(query, persona, retrieved_docs):
    context = retrieved_docs[0][0].page_content if retrieved_docs else ""

    if persona == "Technical Expert":
        return f"""
Based on the retrieved knowledge base, this issue may be related to authentication or configuration.

Technical explanation:
{context}

Recommended troubleshooting steps:
1. Verify the Authorization header.
2. Confirm the token or API key is valid.
3. Check the environment credentials.
4. Review permissions and retry the request.
"""

    elif persona == "Business Executive":
        return f"""
This issue may impact normal operations if users cannot complete the requested workflow.

Summary:
{context}

Recommended next step:
Review the issue based on priority and escalate if business operations are affected.
"""

    else:
        return f"""
I understand this is frustrating. Let's try to resolve it step by step.

Based on the support guide:
{context}

Please follow the suggested steps. If the issue still continues, I will escalate it to a human support representative.
"""

def generate_response(query, persona, retrieved_docs):
    context = "\n\n".join([doc.page_content for doc, score in retrieved_docs])

    if persona == "Technical Expert":
        style = "Detailed technical response with root cause and troubleshooting steps."
    elif persona == "Frustrated User":
        style = "Empathetic, simple, reassuring, and action-oriented response."
    else:
        style = "Concise, impact-focused response with minimal technical jargon."

    prompt = f"""
You are a customer support assistant.

Rules:
- Answer ONLY from the provided context.
- If information is unavailable, state that escalation is needed.
- Do not hallucinate.

Customer Persona:
{persona}

Response Style:
{style}

Knowledge Base Context:
{context}

Customer Question:
{query}

Generate the support response.
"""

    try:
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return fallback_response(query, persona, retrieved_docs)