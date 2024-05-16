import requests
from bs4 import BeautifulSoup
import os

url = "https://darkintaqt.com/blog/item-ids"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, "html.parser")

    img_tags = soup.find_all("td", {"style": "text-align: center;"})

    if not os.path.exists("league_of_legends_images"):
        os.makedirs("league_of_legends_images")

    for img_tag in img_tags:
        img_url = img_tag.find("img")["src"]
        img_name = img_url.split("/")[-1].split("?")[0]
        img_data = requests.get(img_url).content
        with open(os.path.join("league_of_legends_images", img_name), "wb") as img_file:
            img_file.write(img_data)

    print("Imágenes descargadas con éxito.")
else:
    print("Error al acceder a la página web.")
