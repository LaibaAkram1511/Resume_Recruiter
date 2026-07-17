import fitz  # PyMuPDF
from docx import Document


def extract_pdf(uploaded_file):
    """
    Extract text from PDF.
    """

    text = ""

    try:

        pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

        for page in pdf:
            text += page.get_text()

        pdf.close()

    except Exception as e:

        return f"Unable to read PDF.\n\n{e}"

    return clean_text(text)


def extract_docx(uploaded_file):
    """
    Extract text from DOCX.
    """

    text = ""

    try:

        doc = Document(uploaded_file)

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    except Exception as e:

        return f"Unable to read DOCX.\n\n{e}"

    return clean_text(text)


def clean_text(text):
    """
    Remove unnecessary blank lines and spaces.
    """

    lines = text.splitlines()

    cleaned = []

    for line in lines:

        line = line.strip()

        if line:
            cleaned.append(line)

    return "\n".join(cleaned)


def extract_text(uploaded_file):
    """
    Automatically detect file type and extract text.
    """

    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return extract_pdf(uploaded_file)

    elif filename.endswith(".docx"):
        return extract_docx(uploaded_file)

    else:
        return "Unsupported file format."