
import os
import numpy as np

from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types

# 1. Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=api_key)

# 2. Read PDF
pdf = PdfReader("data/sample.pdf")

all_text = ""

for page in pdf.pages:
    all_text += (page.extract_text() or "") + "\n"

if not all_text.strip():
    raise ValueError("No readable text found in the PDF.")

# 3. Create text chunks
chunk_size = 1000
overlap = 200
chunks = []

start = 0

while start < len(all_text):
    chunks.append(all_text[start:start + chunk_size])
    start += chunk_size - overlap

print("PDF loaded successfully!")
print("Total chunks:", len(chunks))

# 4. Generate embeddings for PDF chunks
document_vectors = []

for i in range(0, len(chunks), 20):
    batch = chunks[i:i + 20]

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=batch,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_DOCUMENT"
        )
    )

    document_vectors.extend(
        [item.values for item in response.embeddings]
    )

# 5. Ask a question
question = input("\nAsk something about your PDF: ")

# 6. Generate question embedding
query_response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=question,
    config=types.EmbedContentConfig(
        task_type="QUESTION_ANSWERING"
    )
)

query_vector = np.array(query_response.embeddings[0].values)

# 7. Find relevant chunks
scores = []

for vector in document_vectors:
    vector = np.array(vector)

    similarity = np.dot(query_vector, vector) / (
        np.linalg.norm(query_vector) * np.linalg.norm(vector)
    )

    scores.append(similarity)

top_indices = np.argsort(scores)[-3:][::-1]

context = "\n\n".join(
    chunks[index] for index in top_indices
)

# 8. Ask Gemini using retrieved PDF content
prompt = f"""
You are a PDF question-answering assistant.

Answer the user's question using ONLY the PDF context below.

If the answer is not available in the context,
say: "I could not find this information in the PDF."

PDF CONTEXT:
{context}

USER QUESTION:
{question}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("\n========== PDF CHATBOT ANSWER ==========")
print(response.text)
print("\n========================================")
