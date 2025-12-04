import os
from PyPDF2 import PdfMerger
import re

# Dossier contenant les PDFs
script_dir = os.path.dirname(os.path.abspath(__file__))
pdf_folder = os.path.join(script_dir, "pdf_pages")

# Récupérer tous les PDFs
pdf_files = [f for f in os.listdir(pdf_folder) if f.lower().endswith(".pdf")]

# Fonction pour extraire le numéro de page du nom, ex: page3_img1.pdf → 3
def extract_page_number(name):
    match = re.search(r'page(\d+)', name, re.IGNORECASE)
    return int(match.group(1)) if match else 0

# Trier les fichiers par numéro de page croissant
pdf_files.sort(key=extract_page_number)

# Fusionner les PDFs
merger = PdfMerger()

for pdf_file in pdf_files:
    merger.append(os.path.join(pdf_folder, pdf_file))
    print(f"Ajouté : {pdf_file}")

# PDF final
output_path = os.path.join(script_dir, "manuel_final.pdf")
merger.write(output_path)
merger.close()

print(f"PDF final créé : {output_path}")
