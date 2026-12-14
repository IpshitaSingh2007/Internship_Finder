
import pymupdf

def extract_resume_text(file_path):
    document = pymupdf.open(file_path)

    text = ""

    for page in document:
        text += page.get_text() + "\n"

    document.close()

    return text.strip()


if __name__ == "__main__":
    file_path = input("Enter resume PDF path: ")

    resume_text = extract_resume_text(file_path)

    print("\nExtracted Resume Text:\n")
    print(resume_text)
