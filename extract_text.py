from docling.document_converter import DocumentConverter

def convert_doc(source):
    converter = DocumentConverter()
    result = converter.convert(source)

    return result.document.export_to_dict()

docx_source = "https://calibre-ebook.com/downloads/demos/demo.docx"

result = convert_doc(docx_source)

for i in result["texts"]:
    print(i["orig"])