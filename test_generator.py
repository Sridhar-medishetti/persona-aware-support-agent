from src.persona import detect_persona
from src.retriever import retrieve_documents
from src.generator import generate_response

query = "My API authentication keeps returning 401 errors"

persona = detect_persona(query)

docs = retrieve_documents(query)

response = generate_response(
    query,
    persona,
    docs
)

print("\nPersona:")
print(persona)

print("\nResponse:")
print(response)