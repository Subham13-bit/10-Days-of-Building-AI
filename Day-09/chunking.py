
from pypdf import PdfReader

# Step 1: Read the PDF
pdf = PdfReader("data/sample.pdf")

all_text = ""

for page in pdf.pages:
    all_text += (page.extract_text() or "") + "\n"

# Step 2: Define chunk settings
chunk_size = 1000
overlap = 200

# Step 3: Divide text into chunks
chunks = []

start = 0

while start < len(all_text):
    end = start + chunk_size

    chunk = all_text[start:end]
    chunks.append(chunk)

    start += chunk_size - overlap

# Step 4: Display results
print("Total characters:", len(all_text))
print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])

print("\nSecond chunk:")
print(chunks[1])
