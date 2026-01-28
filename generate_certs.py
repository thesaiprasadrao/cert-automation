import csv
import os
import io
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import landscape, A4
from PyPDF2 import PdfReader, PdfWriter

TEMPLATE = "example_cert.pdf"
CSV_FILE = "example.csv"
FONT_FILE = "Italianno-Regular.ttf"
OUTPUT_DIR = "example_certs"

FONT_SIZE = 48
TEXT_COLOR = (1, 1, 1)
TEXT_POS = (510, 300)

def register_font():
    try:
        pdfmetrics.registerFont(TTFont("F", FONT_FILE))
        return "F"
    except:
        return "Helvetica"

def make_overlay(text, font):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=landscape(A4))
    c.setFont(font, FONT_SIZE)
    c.setFillColorRGB(*TEXT_COLOR)
    c.drawCentredString(TEXT_POS[0], TEXT_POS[1], text)
    c.save()
    buffer.seek(0)
    return buffer

def make_certificate(name, font):
    overlay = PdfReader(make_overlay(name, font))
    base = PdfReader(open(TEMPLATE, "rb"))
    writer = PdfWriter()

    page = base.pages[0]
    page.merge_page(overlay.pages[0])
    writer.add_page(page)

    path = os.path.join(OUTPUT_DIR, f"{name}.pdf")
    with open(path, "wb") as f:
        writer.write(f)

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    font = register_font()

    with open(CSV_FILE, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("Name", "").strip()
            if name:
                make_certificate(name, font)

if __name__ == "__main__":
    main()
