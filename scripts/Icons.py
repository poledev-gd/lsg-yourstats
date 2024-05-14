import os
import requests

def descargar_imagen(url, nombre_archivo):
    with open(nombre_archivo, 'wb') as archivo:
        respuesta = requests.get(url)
        archivo.write(respuesta.content)

directorio_destino = 'iconos_lol'
os.makedirs(directorio_destino, exist_ok=True)

url_base = 'https://lolmath.net/articles/summoner-icons/'

for i in range(6545):
    url_imagen = f"{url_base}{i}.webp"
    nombre_archivo = os.path.join(directorio_destino, f"{i}.webp")
    descargar_imagen(url_imagen, nombre_archivo)
    print(f"Descargando imagen {i}.webp")

print("Descarga completa.")
