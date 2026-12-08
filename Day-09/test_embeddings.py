
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Sample sentences
sentences = [
    "I love learning artificial intelligence.",
    "I enjoy studying AI.",
    "I like playing cricket."
]

# Generate embeddings
response = client.models.embed_content(
    model="gemini-embedding-2",
    contents=sentences
)

# Display results
for i, embedding in enumerate(response.embeddings):
    print(f"\nSentence {i + 1}: {sentences[i]}")
    print("Embedding dimensions:", len(embedding.values))
    print("First 5 values:", embedding.values[:5])

print("\nEmbeddings generated successfully!")
