import pymupdf

def upload_file(file_byte: bytes):
    doc= pymupdf.open(filename=file_byte, filetype="pdf")
    text= ""
    for page in doc:
        text= text + page.get_text()

    doc.close()
    return text