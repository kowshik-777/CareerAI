
import pymupdf
from pathlib import Path


def extract_resume_text(pdf_path):
    """Extract text from a PDF resume."""

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError("Resume PDF not found!")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Please upload a PDF file.")

    extracted_text = []

    with pymupdf.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text()

            if page_text.strip():
                extracted_text.append(page_text)

    return "\n".join(extracted_text)


if __name__ == "__main__":

    file_path = input("Enter resume PDF path: ")

    try:
        resume_text = extract_resume_text(file_path)

        print("\n========== RESUME CONTENT ==========")
        print(resume_text)

        print("\n========== SKILL EXTRACTION ==========")

        from skill_extractor import extract_skills

        skills = extract_skills(resume_text)

        print("Detected Skills:", skills)

    except Exception as error:
        print("Error:", error)
