from regexAndChunkingToolsHoon import regexAndChunkingToolsHoon
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
import os
from openai import OpenAI
# Initialize OpenAI client
load_dotenv()

# Read your markdown file
with open("RagNotes20250823.md", "r", encoding="utf-8") as f:
    markdown_text = f.read()
#
regexChunkingTool = regexAndChunkingToolsHoon()

#
for block in regexChunkingTool.parse_markdown_blocks(markdown_text):
    regexChunkingTool.addData(
        block["section"],
        block["subsection"],
        block["topic"],
        block["content"]
    )

# Initialize ChromaDB client
chroma_client = chromadb.PersistentClient(path="./RagChunkNotesHoon")


# Define OpenAI embedding function
embedding_function = embedding_functions.OpenAIEmbeddingFunction(
    api_key=os.environ.get("OPENAI_API_KEY"),
    model_name="text-embedding-3-small"
)

# Create a new collection
collection = chroma_client.create_collection(
    name="markdown_rag_notes",
    embedding_function=embedding_function
)

# Generate embeddings with text-embedding-3-small
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
documents = regexChunkingTool.getContent()
embeddings = []
for doc in documents:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=doc
    )
    embeddings.append(response.data[0].embedding)

# Add to collection
collection.add(
    documents=documents,
    embeddings=embeddings,
    metadatas=[
        {"section": s, "subsection": ss, "topic": t}
        for s, ss, t in zip(regexChunkingTool.getSections(), regexChunkingTool.getSubsections(), regexChunkingTool.getTopics())
    ],
    ids=[str(i) for i in range(len(documents))]
)

results = collection.query(
    query_texts=["tell me how relevancy of a document is measured"],
    where={"subsection": "Precision and Recall"},
    n_results=2
)
print(results)