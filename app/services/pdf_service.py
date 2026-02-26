import fitz

async def split_pdf_pages(file_bytes: bytes):
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    pages = []

    for i, page in enumerate(doc):
        pages.append({
            "page_number": i,
            "text": page.get_text()
        })

    return pages