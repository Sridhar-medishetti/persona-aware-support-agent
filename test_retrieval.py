from src.persona import detect_persona
from src.retriever import retrieve_documents

query = "My API token is returning 401 unauthorized"

persona = detect_persona(query)

print("Persona:", persona)

results = retrieve_documents(query)

for doc, score in results:
    print("\nSource:", doc.metadata.get("source"))
    print("Score:", score)
    print(doc.page_content[:200])