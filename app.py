import streamlit as st
from src.persona import detect_persona
from src.retriever import retrieve_documents
from src.generator import generate_response
from src.escalation import should_escalate
from src.handoff import generate_handoff_summary

st.set_page_config(page_title="Persona-Aware Support Agent", page_icon="🤖")

st.title("🤖 Persona-Aware Customer Support Agent")
st.write("Built using Persona Detection, RAG, FAISS, and Human Escalation.")

if "conversation" not in st.session_state:
    st.session_state.conversation = []

if "dissatisfaction_count" not in st.session_state:
    st.session_state.dissatisfaction_count = 0

query = st.chat_input("Ask your support question...")

if query:
    st.session_state.conversation.append({"role": "user", "message": query})

    if "still not working" in query.lower() or "not satisfied" in query.lower():
        st.session_state.dissatisfaction_count += 1

    persona = detect_persona(query)
    docs = retrieve_documents(query)
    response = generate_response(query, persona, docs)
    escalate, reason = should_escalate(query, docs, st.session_state.dissatisfaction_count)

    st.subheader("User Message")
    st.write(query)

    st.subheader("Detected Persona")
    st.success(persona)

    st.subheader("Retrieved Sources")
    for doc, score in docs:
        st.write(f"Source: `{doc.metadata.get('source')}` | Score: `{score:.2f}`")

    st.subheader("Generated Response")
    st.write(response)

    st.subheader("Escalation Status")
    if escalate:
        st.error(f"Escalation Required: {reason}")
        summary = generate_handoff_summary(
            persona,
            query,
            st.session_state.conversation,
            docs,
            reason
        )
        st.subheader("Human Handoff Summary")
        st.json(summary)
    else:
        st.success("No escalation required")

    st.session_state.conversation.append({"role": "assistant", "message": response})