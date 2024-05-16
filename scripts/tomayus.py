import os

def rename_images(folder_path):
    if not os.path.isdir(folder_path):
        print("La ruta especificada no es una carpeta válida.")
        return

    files = os.listdir(folder_path)

    for file in files:
        if file.lower().endswith('.png'):
            filename, extension = os.path.splitext(file)
            new_filename = filename.upper() + extension
            os.rename(os.path.join(folder_path, file), os.path.join(folder_path, new_filename))
            print(f"Archivo renombrado: {file} -> {new_filename}")

folder_path = r"C:/Users/Oscar/Desktop/DAW-2/Projecto/projecte-aplicaci-web-servidor-steve-wozniak/public/img/brawl/brawler_images"

rename_images(folder_path)