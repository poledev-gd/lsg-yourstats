import requests
from bs4 import BeautifulSoup

def obtener_nombres_campeones(url):
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser') 
        tabla = soup.find('table')
        nombres_campeones = []
        for fila in tabla.find_all('tr')[1:]:
            celda_nombre = fila.find_all('td')[3]
            nombre_campeon = celda_nombre.text.strip()
            nombre_campeon = nombre_campeon.replace("'", "`")
            nombres_campeones.append(nombre_campeon)
        
        return nombres_campeones
    else:
        print("Error al realizar la solicitud HTTP:", response.status_code)
        return None

url_pagina = 'https://darkintaqt.com/blog/champ-ids'

nombres_campeones = obtener_nombres_campeones(url_pagina)

if nombres_campeones:
    for nombre in nombres_campeones:
        print(nombre)
