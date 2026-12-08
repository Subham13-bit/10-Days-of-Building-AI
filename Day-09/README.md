
# Chat with PDF using Gemini AI

A beginner-friendly Retrieval-Augmented Generation (RAG)
application that allows users to ask questions about PDF
documents using Google's Gemini API.

## Features

- Upload PDF documents
- Extract text from PDFs
- Split text into smaller chunks
- Generate text embeddings
- Retrieve relevant information using cosine similarity
- Generate answers using Gemini AI
- Interactive Streamlit interface

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF
- NumPy
- Python-dotenv

## How to Run

1. Clone this repository.
2. Navigate to the DAY09 folder.
3. Create a virtual environment.
4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file and add:

   GEMINI_API_KEY=your_api_key_here

6. Run:

   streamlit run app.py

## Project Workflow

PDF Upload → Text Extraction → Chunking →
Embeddings → Similarity Search → Gemini Response

## Author

Subham Panda
