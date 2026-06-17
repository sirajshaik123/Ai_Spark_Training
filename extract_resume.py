import pdfplumber

pdf_path = r"resumes\Shaik_Siraj_Resume1 (2).pdf"

text = ""

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

with open("resume_text.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("Resume text saved successfully!")