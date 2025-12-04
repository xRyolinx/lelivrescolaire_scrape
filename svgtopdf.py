import os
import base64
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Dossier SVG et dossier PDF de sortie
script_dir = os.path.dirname(os.path.abspath(__file__))
svg_folder = os.path.join(script_dir, "svgs")
pdf_folder = os.path.join(script_dir, "pdf_pages")
os.makedirs(pdf_folder, exist_ok=True)

# Chrome headless
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--window-size=1200,1600")

# Driver automatique
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Parcourir tous les fichiers SVG sans les trier
for svg_file in os.listdir(svg_folder):
    if not svg_file.lower().endswith(".svg"):
        continue

    svg_path = os.path.abspath(os.path.join(svg_folder, svg_file))
    driver.get("file:///" + svg_path)  # ouvre le SVG dans Chrome
    time.sleep(1)  # attendre le rendu

    # Export PDF via Chrome DevTools (récupération base64)
    result = driver.execute_cdp_cmd("Page.printToPDF", {"printBackground": True})
    pdf_bytes = base64.b64decode(result['data'])

    # Même nom que le SVG mais extension .pdf
    pdf_name = os.path.splitext(svg_file)[0] + ".pdf"
    pdf_path = os.path.join(pdf_folder, pdf_name)

    with open(pdf_path, "wb") as f:
        f.write(pdf_bytes)

    print(f"{svg_file} → {pdf_name} exporté")

driver.quit()
print("Tous les SVG ont été convertis en PDF dans le dossier 'pdf_pages'.")
