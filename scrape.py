import os
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
import time

# Créer un dossier pour sauvegarder les SVG
save_folder = "svgs"
os.makedirs(save_folder, exist_ok=True)

# Options Chrome
chrome_options = Options()
chrome_options.add_argument("--headless")  # facultatif

# Initialisation du driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# URL de départ
url = "https://www.lelivrescolaire.fr/page/48151371?boardId=sUjkbkZad7NtcQW3pQhqO&num=0&singlePageIndex=1"
driver.get(url)
time.sleep(3)

page_counter = 1

while True:
    # Récupérer toutes les balises <img>
    images = driver.find_elements(By.TAG_NAME, "img")

    # Filtrer les SVG du domaine assets.lls.fr/pages/
    svg_urls = [
        img.get_attribute("src")
        for img in images
        if "https://assets.lls.fr/pages/" in img.get_attribute("src") and img.get_attribute("src").endswith(".svg")
    ]

    # Télécharger chaque SVG
    for i, svg_url in enumerate(svg_urls):
        response = requests.get(svg_url)
        if response.status_code == 200:
            filename = f"page{page_counter}_img{i+1}.svg"
            filepath = os.path.join(save_folder, filename)
            with open(filepath, "wb") as f:
                f.write(response.content)
            print(f"Téléchargé : {filename}")
        else:
            print(f"Erreur téléchargement : {svg_url}")

    # Essayer de cliquer sur le bouton "page suivante"
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, "a[class*='rightPageLink']")
        next_button.click()
        time.sleep(2)
        page_counter += 1
    except NoSuchElementException:
        print("Plus de page suivante. Fin du scraping.")
        break

driver.quit()
