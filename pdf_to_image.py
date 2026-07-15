import fitz
import os

pdf_path = "data/input/exam.pdf"
output_folder = "data/output"

os.makedirs(output_folder, exist_ok=True)

doc = fitz.open(pdf_path)

for page_num in range(len(doc)):
    page = doc.load_page(page_num)
    pix = page.get_pixmap(dpi=300)

    output_path = os.path.join(output_folder, f"page_{page_num + 1}.png")

    pix.save(output_path)   # Save the image

    print(f"Saved: {output_path}")

doc.close()