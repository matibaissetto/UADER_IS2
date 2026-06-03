"""get_jason.py - Módulo para lectura de tokens desde archivo JSON"""
# copyright UADER-FCyT-IS2©2024 todos los derechos reservados

import json
import sys


class JasonReader:
    """Clase Singleton para leer claves de archivos JSON"""

    _instance = None

    def __new__(cls):
        """Implementación del patrón Singleton"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Inicializador - solo se ejecuta una vez por Singleton"""
        if not hasattr(self, '_initialized'):
            self._initialized = True
            self.version = "1.1"

    def read_key(self, jsonfile, jsonkey='token1'):
        """
        Lee un archivo JSON y devuelve el valor de una clave.

        Args:
            jsonfile (str): Ruta del archivo JSON
            jsonkey (str): Clave a buscar (default: 'token1')

        Returns:
            str: Valor de la clave o mensaje de error
        """
        try:
            with open(jsonfile, 'r', encoding='utf-8') as myfile:
                data = myfile.read()
            obj = json.loads(data)

            if jsonkey in obj:
                return str(obj[jsonkey])

            return f"Error: La clave '{jsonkey}' no existe. Claves: {list(obj.keys())}"

        except FileNotFoundError:
            return f"Error: No se encontró el archivo '{jsonfile}'"
        except json.JSONDecodeError:
            return f"Error: El archivo '{jsonfile}' no es un JSON válido"

    def get_version(self):
        """Devuelve la versión del programa"""
        return self.version


def main():
    """Función principal para ejecución desde línea de comandos"""
    reader = JasonReader()

    if len(sys.argv) >= 2 and sys.argv[1] == '-v':
        print(f"Versión: {reader.get_version()}")
        return

    if len(sys.argv) < 2:
        print("Error: Debe especificar el archivo JSON")
        print("Uso: python get_jason.py <archivo.json> [clave]")
        print("      python get_jason.py -v  (para ver versión)")
        return

    jsonfile = sys.argv[1]

    if len(sys.argv) >= 3:
        jsonkey = sys.argv[2]
    else:
        jsonkey = 'token1'

    resultado = reader.read_key(jsonfile, jsonkey)
    print(resultado)


if __name__ == "__main__":
    main()
