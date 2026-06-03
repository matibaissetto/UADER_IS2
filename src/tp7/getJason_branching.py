"""getJason_branching.py - Branching by abstraction para migrar a versión OOP"""
# copyright UADER-FCyT-IS2©2024 todos los derechos reservados

import json
import sys

# ============================================================
# ABSTRACCIÓN (la interfaz que ambas versiones cumplen)
# ============================================================

class JasonProcessor:
    """Abstracción para el procesamiento de archivos JSON"""
    
    def read_key(self, jsonfile, jsonkey='token1'):
        """Lee una clave de un archivo JSON"""
        raise NotImplementedError
    
    def get_version(self):
        """Devuelve la versión del procesador"""
        raise NotImplementedError


# ============================================================
# IMPLEMENTACIÓN VIEJA (procedural, como estaba en TP6)
# ============================================================

class JasonProcessorViejo(JasonProcessor):
    """Versión vieja (procedural) - compatible con la abstracción"""
    
    def __init__(self):
        self.version = "1.0"
    
    def read_key(self, jsonfile, jsonkey='token1'):
        try:
            with open(jsonfile, 'r') as myfile:
                data = myfile.read()
            obj = json.loads(data)
            
            if jsonkey in obj:
                return str(obj[jsonkey])
            else:
                return f"Error: La clave '{jsonkey}' no existe. Claves: {list(obj.keys())}"
                
        except FileNotFoundError:
            return f"Error: No se encontró el archivo '{jsonfile}'"
        except json.JSONDecodeError:
            return f"Error: El archivo '{jsonfile}' no es un JSON válido"
    
    def get_version(self):
        return self.version


# ============================================================
# IMPLEMENTACIÓN NUEVA (OOP con Singleton)
# ============================================================

class JasonProcessorNuevo(JasonProcessor):
    """Versión nueva (OOP con Singleton)"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not hasattr(self, '_initialized'):
            self._initialized = True
            self.version = "1.1"
    
    def read_key(self, jsonfile, jsonkey='token1'):
        try:
            with open(jsonfile, 'r') as myfile:
                data = myfile.read()
            obj = json.loads(data)
            
            if jsonkey in obj:
                return str(obj[jsonkey])
            else:
                return f"Error: La clave '{jsonkey}' no existe. Claves: {list(obj.keys())}"
                
        except FileNotFoundError:
            return f"Error: No se encontró el archivo '{jsonfile}'"
        except json.JSONDecodeError:
            return f"Error: El archivo '{jsonfile}' no es un JSON válido"
    
    def get_version(self):
        return self.version


# ============================================================
# FEATURE FLAG - decidir qué versión usar
# ============================================================
# Cambiar esta variable a False para usar la versión vieja
USAR_VERSION_NUEVA = False


def get_processor():
    """Fábrica que devuelve la implementación activa según el feature flag"""
    if USAR_VERSION_NUEVA:
        return JasonProcessorNuevo()
    else:
        return JasonProcessorViejo()


# ============================================================
# MAIN
# ============================================================

def main():
    processor = get_processor()
    
    if len(sys.argv) >= 2 and sys.argv[1] == '-v':
        print(f"Versión: {processor.get_version()}")
        return
    
    if len(sys.argv) < 2:
        print("Error: Debe especificar el archivo JSON")
        print("Uso: python getJason_branching.py <archivo.json> [clave]")
        print("      python getJason_branching.py -v  (para ver versión)")
        return
    
    jsonfile = sys.argv[1]
    
    if len(sys.argv) >= 3:
        jsonkey = sys.argv[2]
    else:
        jsonkey = 'token1'
    
    resultado = processor.read_key(jsonfile, jsonkey)
    print(resultado)


if __name__ == "__main__":
    main()