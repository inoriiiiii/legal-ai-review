from docx import Document


def create_report(content, filename):

    doc = Document()

    doc.add_heading(
        "合同AI审查报告",
        level=1
    )


    doc.add_paragraph(content)


    doc.save(filename)
