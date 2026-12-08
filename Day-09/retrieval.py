
import os
import numpy as np

from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# 2. Extract PDF text
pdf = PdfReader("data/sample.pdf")

all_text = ""

for page in pdf.pages:
    all_text += (page.extract_text() or "") + "\n"

# 3. Divide text into chunks
chunk_size = 1000
overlap = 200

chunks = []
start = 0

while start < len(all_text):
    end = start + chunk_size
    chunks.append(all_text[start:end])
    start += chunk_size - overlap

print("Total chunks:", len(chunks))

# 4. Generate embeddings for PDF chunks
document_vectors = []

print("\nGenerating PDF embeddings...")

for i in range(0, len(chunks), 20):
    batch = chunks[i:i + 20]

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=batch,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    for embedding in response.embeddings:
        document_vectors.append(embedding.values)

print("PDF embeddings generated!")

# 5. Ask a question
question = input("\nAsk a question about your PDF: ")

# 6. Generate question embedding
query_response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question,
    config=types.EmbedContentConfig(
        task_type="QUESTION_ANSWERING"
    )
)

query_vector = np.array(
    query_response.embeddings[0].values
)

# 7. Calculate cosine similarity
similarities = []

for vector in document_vectors:
    vector = np.array(vector)

    similarity = np.dot(query_vector, vector) / (
        np.linalg.norm(query_vector) *
        np.linalg.norm(vector)
    )

    similarities.append(similarity)

# 8. Find the three most relevant chunks
top_indices = np.argsort(similarities)[-3:][::-1]

print("\nMost relevant PDF sections:")

for rank, index in enumerate(top_indices, start=1):
    print(f"\n--- Result {rank} ---")
    print("Similarity:", round(similarities[index], 4))
    print(chunks[index][:500])

print("\nRetrieval completed successfully!")
