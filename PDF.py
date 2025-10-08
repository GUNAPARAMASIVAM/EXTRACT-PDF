import PyPDF2

pdfFILE = open(r'c:\Users\gunap\Desktop\NM in desk.pdf', 'rb')
pdfReader = PyPDF2.PdfReader(pdfFILE)

with open('output.txt', 'w', encoding='utf-8') as note_file:
    for page in pdfReader.pages:
        text = page.extract_text()
        if text:
            note_file.write(text)
            note_file.write('\n\n')  # Separate pages with blank lines

pdfFILE.close()
