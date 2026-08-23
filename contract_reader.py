from docx import Document


def read_contract(path):

    doc = Document(path)

    content = []

    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()

        if text:
            content.append(text)

    return "\n".join(content)
