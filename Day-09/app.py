
import os
import io
import numpy as np
import streamlit as st

from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
from google.genai import types

# -----------------------------
# 1. Page configuration
# -----------------------------
st.set_page_config(
    page_title="Chat with PDF - Gemini",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Chat with PDF")
st.caption("Upload a PDF and ask questions about its contents using Gemini AI.")

# -----------------------------
# 2. Load Gemini API
# -----------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

# -----------------------------
# 3. Session state
# -----------------------------
if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "vectors" not in st.session_state:
    st.session_state.vectors = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "filename" not in st.session_state:
    st.session_state.filename = None

# -----------------------------
# 4. Text chunking function
# -----------------------------
def create_chunks(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0

    while start < len(text):
        chunks.append(text[start:start + chunk_size])
        start += chunk_size - overlap

    return chunks

# -----------------------------
# 5. Embedding function
# -----------------------------
def create_embeddings(chunks):
    vectors = []

    for i in range(0, len(chunks), 20):
        batch = chunks[i:i + 20]

        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=batch,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT"
            )
        )

        vectors.extend(
            [item.values for item in response.embeddings]
        )

    return np.array(vectors)

# -----------------------------
# 6. PDF upload section
# -----------------------------
st.subheader("Upload your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Process PDF", type="primary"):

        try:
            with st.spinner("Reading and processing your PDF..."):

                # Read PDF
                pdf = PdfReader(
                    io.BytesIO(uploaded_file.getvalue())
                )

                all_text = ""

                for page in pdf.pages:
                    all_text += (
                        page.extract_text() or ""
                    ) + "\n"

                if not all_text.strip():
                    st.error("No readable text found in this PDF.")
                    st.stop()

                # Create chunks
                chunks = create_chunks(all_text)

                # Generate embeddings
                vectors = create_embeddings(chunks)

                # Save in session
                st.session_state.chunks = chunks
                st.session_state.vectors = vectors
                st.session_state.filename = uploaded_file.name
                st.session_state.messages = []

            st.success("PDF processed successfully!")

        except Exception as error:
            st.error(f"PDF processing failed: {error}")

# -----------------------------
# 7. Display document status
# -----------------------------
if st.session_state.vectors is not None:

    st.divider()

    st.success(
        f"Document ready: {st.session_state.filename}"
    )

    st.write(
        f"Total text chunks: {len(st.session_state.chunks)}"
    )

    st.subheader("Chat with your PDF")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # -----------------------------
    # 8. Ask questions
    # -----------------------------
    question = st.chat_input(
        "Ask a question about your PDF..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        try:
            with st.spinner("Finding the answer..."):

                # Generate question embedding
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

                # Calculate similarity
                vectors = st.session_state.vectors

                similarities = (
                    vectors @ query_vector
                ) / (
                    np.linalg.norm(vectors, axis=1)
                    * np.linalg.norm(query_vector)
                    + 1e-10
                )

                # Retrieve top 3 chunks
                top_indices = np.argsort(
                    similarities
                )[-3:][::-1]

                context = "\n\n".join(
                    st.session_state.chunks[index]
                    for index in top_indices
                )

                # Ask Gemini
                prompt = f"""
                You are a PDF question-answering assistant.

                Answer using only the information in the
                provided PDF context.

                If the answer is unavailable, say:
                "I could not find this information in the PDF."

                PDF CONTEXT:
                {context}

                USER QUESTION:
                {question}
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                answer = response.text or (
                    "Gemini did not return a text response."
                )

            with st.chat_message("assistant"):
                st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"Something went wrong: {error}")

else:
    st.info("Upload a PDF and click Process PDF to begin.")
