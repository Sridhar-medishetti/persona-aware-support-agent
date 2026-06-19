# Persona-Aware Customer Support Agent

An AI-powered customer support agent that detects user personas, retrieves relevant support knowledge using RAG, generates persona-adaptive responses, and escalates unresolved or sensitive issues to human support.

## Tech Stack

- Python 3.11+
- Streamlit
- LangChain
- FAISS
- Sentence Transformers
- Gemini API
- Python Dotenv

## Features

- Persona detection
- RAG-based document retrieval
- FAISS vector search
- Persona-adaptive response generation
- Escalation logic
- Human handoff summary
- Streamlit chatbot interface

## Supported Personas

1. Technical Expert  
2. Frustrated User  
3. Business Executive  

## Architecture

User Query  
→ Persona Detection  
→ Knowledge Base Retrieval  
→ Response Generation  
→ Escalation Check  
→ Human Handoff Summary

## Setup Instructions

```bash
git clone <your-repo-url>
cd persona-support-agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt


Create .env:

GOOGLE_API_KEY=your_api_key_here

Run ingestion:

python ingest.py

Run app:

streamlit run app.py
Example Queries
Can you explain why my API authentication is failing with a 401 error?
I tried everything and password reset is not working.
How will this dashboard issue impact operations and what is the SLA?
I was charged twice and need a refund immediately.
My data export keeps failing repeatedly.
Escalation Logic

The system escalates when:

No relevant document is found
Retrieval confidence is low
User remains dissatisfied
Billing/refund/legal/account-sensitive issue is detected
Known Limitations
Gemini quota may limit live LLM responses
Current persona detection uses keyword-based rules
FAISS vectorstore is local
No production authentication system
Future Improvements
Add LangGraph workflow
Add feedback collection
Add admin dashboard
Add database storage
Add live human approval workflow