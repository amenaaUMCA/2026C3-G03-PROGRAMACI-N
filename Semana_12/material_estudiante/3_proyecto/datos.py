"""PROYECTO · PARTE 1 (GUIADA) — datos.py: cargar y preparar
Este módulo SOLO lee y prepara datos. No usa menú ni input.

  cargar_datos(ruta)
      Con try/except: devuelve el DataFrame del archivo.
      Si el archivo no existe (FileNotFoundError), muestra un mensaje y devuelve None.

  agregar_saldo(datos)
      Devuelve una COPIA de datos con la columna "Saldo" (nacimientos - defunciones).
      La tabla original no debe cambiar.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe ambas funciones.

Compruebe: python verificar.py datos
"""
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"


# Escriba TODO su código debajo de esta línea

def cargar_datos(ruta = DATOS):
    """Devuelve un DataFrame con los datos del archivo CSV en ruta.
    Si el archivo no existe, muestra un mensaje y devuelve None.
    """
    try:
        datos = pd.read_csv(ruta, sep=";", encoding="utf-8")
        return datos
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no se encontró.")
        return None
    


