import json

# Definimos la ruta del archivo (ajustada al entorno DEVASC)
file_path = "myfile.json" 

# Abrimos el archivo y cargamos su contenido en la variable json_file
with open(file_path, "r") as file:
    json_file = json.load(file)

# Verificación de los datos cargados
print("--- Contenido de la variable json_file ---")
print(json_file)