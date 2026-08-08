from pypdf import PdfReader
import os

pdf_folder = "data"
output_folder = "output"

def extract_pdfs():

    # Create the output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    for file in os.listdir(pdf_folder):
        if file.endswith(".pdf"):

            pdf_path = os.path.join(pdf_folder, file)

            reader = PdfReader(pdf_path)

            text = ""

            for page in reader.pages:
             text += page.extract_text() or ""

             # Create output filename
             txt_filename = file.replace(".pdf", ".txt")
             txt_path = os.path.join(output_folder, txt_filename)

             # Save text into a file
            with open(txt_path, "w", encoding="utf-8") as f:
                 f.write(text)

            print(f"Saved: {txt_filename}")
