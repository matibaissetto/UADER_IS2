import json
import sys

# Verificar que se pasó el archivo como argumento
if len(sys.argv) < 2:
    print("Error: Debe especificar el archivo JSON")
    print("Uso: python getJason.py <archivo.json> [clave]")
    sys.exit(1)

jsonfile = sys.argv[1]

# Si se pasa un segundo argumento, usarlo como clave; si no, usar 'token1' por defecto
if len(sys.argv) >= 3:
    jsonkey = sys.argv[2]
else:
    jsonkey = 'token1'

# Leer y procesar el archivo
try:
    with open(jsonfile, 'r') as myfile:
        data = myfile.read()
    obj = json.loads(data)
    
    # Verificar que la clave existe en el JSON
    if jsonkey in obj:
        print(str(obj[jsonkey]))
    else:
        print(f"Error: La clave '{jsonkey}' no existe en el archivo JSON")
        print(f"Claves disponibles: {list(obj.keys())}")
        sys.exit(1)
        
except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{jsonfile}'")
    sys.exit(1)
except json.JSONDecodeError:
    print(f"Error: El archivo '{jsonfile}' no es un JSON válido")
    sys.exit(1)