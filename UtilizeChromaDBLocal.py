import chromadb
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

# Reference Local ChromaDB
chroma_client = chromadb.PersistentClient(path="./RagChunkNotesHoon")
collection = chroma_client.get_or_create_collection("markdown_rag_notes")

# Manually embed the query with the same model you used for adding docs
query_embedding = client.embeddings.create(
    model="text-embedding-3-small",  # or gpt-4-embedding if that’s what you used
    input="tell me how relevancy of a document is measured"
).data[0].embedding

# Query using precomputed embeddings
results = collection.query(
    query_embeddings=[query_embedding],
    where={"subsection": "Precision and Recall"},
    n_results=2
)

print(results)