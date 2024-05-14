import requests
import os

nombres_brawlers = [
    'Shelly', 'Nita', 'Colt', '8-Bit', 'Rico', 'Carl', 'Colette', 'Lola', 'Tara', 'Pearl', 'Eve', 'R-T', 'Chuck',
    'Spike', 'Surge', 'Chester', 'Tank', 'Bull', 'El Primo', 'Rosa', 'Darryl', 'Jacky', 'Frank', 'Bibi', 'Ash',
    'Hank', 'Buster', 'Meg', 'Assassin', 'Stu', 'Edgar', 'Sam', 'Mortis', 'Buzz', 'Fang', 'Mico', 'Crow', 'Leon',
    'Cordelius', 'Melodie', 'Support', 'Poco', 'Gus', 'Pam', 'Max', 'Byron', 'Ruffs', 'Gray', 'Doug', 'Kit',
    'Controller', 'Jessie', 'Bo', 'Emz', 'Griff', 'Gale', 'Gene', 'Mr.P', 'Squeak', 'Lou', 'Otis', 'Willow',
    'Charlie', 'Sandy', 'Amber', 'Artillery', 'Barley', 'Dynamike', 'Tick', 'Penny', 'Grom', 'Larry&Lawrie',
    'Sprout', 'Marksman', 'Brock', 'Piper', 'Bea', 'Nani', 'Bonnie', 'Belle', 'Mandy', 'Maisie', 'Janet', 'Angelo'
]
nombresC= ['Larry_&_Lawrie','El_Primo']
url_base = 'https://cdn-old.brawlify.com/brawler-bs/'

if not os.path.exists('brawler_images'):
    os.makedirs('brawler_images')

for nombre in nombresC:
    url_imagen = f'{url_base}{nombre}.png'
    imagen_response = requests.get(url_imagen)
    with open(f'brawler_images/{nombre}.png', 'wb') as f:
        f.write(imagen_response.content)
    print(f"Imagen guardada: {nombre}.png")
