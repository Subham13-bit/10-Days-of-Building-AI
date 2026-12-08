
from pypdf import PdfReader

# Open the PDF file
pdf = PdfReader("data/sample.pdf")

# Count the pages
print("Total pages:", len(pdf.pages))

# Extract text from every page
all_text = ""

for page_number, page in enumerate(pdf.pages, start=1):
    text = page.extract_text() or ""

    print(f"\n--- Page {page_number} ---")
    print(text)

    all_text += text + "\n"

# Check whether text was extracted
if all_text.strip():
    print("\nPDF text extracted successfully!")
    print("Total characters:", len(all_text))
else:
    print("\nNo readable text found in this PDF.")
