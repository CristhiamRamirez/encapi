"""
busqueda_combinacion.py

Este módulo permite encontrar una combinación de elementos de un conjunto de candidatos
(tanto positivos como negativos), cuya suma se aproxime a un valor objetivo,
dentro de una tolerancia fija (no porcentual). Se detiene al encontrar la primera
combinación válida.

Flujo general:
---------------
1. `encontrar_combinacion()` es la función principal.
2. Llama a `preprocesar_candidatos()` para limpiar y preparar los datos.
   - Si un único valor ya cumple, se devuelve directamente.
3. Intenta encontrar una combinación válida con `buscar_combinacion_podada()`,
   que usa ordenamiento y poda temprana.
4. Si no se encuentra nada, se usa `buscar_combinacion_completa()`, una búsqueda
   exhaustiva sin podas.

Todas las funciones devuelven una lista con las claves (identificadores) de los candidatos
que forman la combinación válida.

Requisitos:
- Python 3.6+

"""

from itertools import combinations


def preprocesar_candidatos(datos):
    """
    Elimina candidatos descalificados, valores nulos o irrelevantes,
    y detecta si existe una solución trivial con un único valor.
    """
    valor = datos["valor"]
    tolerancia = datos.get("tolerancia", 0)
    descalificados = set(datos["candidatos descalificados"])

    candidatos_filtrados = {}

    for clave, val in datos["candidatos totales"].items():
        if clave in descalificados:
            continue
        if val == 0:
            continue

        # Solución directa
        if abs(val - valor) <= tolerancia:
            return {clave: val}, True

        # Descartar valores fuera de un rango razonable (ajustable)
        if abs(val) > abs(valor) + abs(tolerancia) * 3:
            continue

        candidatos_filtrados[clave] = val

    return candidatos_filtrados, False


def buscar_combinacion_podada(candidatos, valor, tolerancia):
    """
    Búsqueda optimizada usando poda temprana y ordenamiento.
    Prioriza eficiencia y finaliza en la primera combinación válida encontrada.
    """
    ordenados = sorted(candidatos.items(), key=lambda x: abs(x[1]), reverse=True)
    claves = [k for k, _ in ordenados]
    valores = [v for _, v in ordenados]

    for r in range(1, len(valores) + 1):
        for indices in combinations(range(len(valores)), r):
            suma = 0
            negativos = 0

            for i in indices:
                suma += valores[i]
                if valores[i] < 0:
                    negativos += 1

                # Poda si nos pasamos del valor y no hay negativos para compensar
                if suma > valor + tolerancia and negativos == 0:
                    break

            if abs(suma - valor) <= tolerancia:
                return [claves[i] for i in indices]

    return None


def buscar_combinacion_completa(candidatos, valor, tolerancia):
    """
    Búsqueda exhaustiva de combinaciones sin ninguna optimización.
    Se utiliza solo como respaldo si la búsqueda rápida falla.
    """
    claves = list(candidatos.keys())
    valores = list(candidatos.values())

    for r in range(1, len(valores) + 1):
        for indices in combinations(range(len(valores)), r):
            suma = sum(valores[i] for i in indices)
            if abs(suma - valor) <= tolerancia:
                return [claves[i] for i in indices]

    return None


def encontrar_combinacion(datos):
    """
    Función principal del módulo. Orquesta la búsqueda y retorna la primera
    combinación válida encontrada (o None si no existe).
    """
    valor = datos["valor"]
    tolerancia = datos.get("tolerancia", 0)

    candidatos, solucion_directa = preprocesar_candidatos(datos)
    if solucion_directa:
        return list(candidatos.keys())

    resultado = buscar_combinacion_podada(candidatos, valor, tolerancia)
    if resultado:
        return resultado

    return buscar_combinacion_completa(candidatos, valor, tolerancia)


# Ejemplo de uso
if __name__ == "__main__":
    entrada = {
        "valor": 1500,
        "candidatos totales": {
            "0114875": 1000,
            "8789964": 500,
            "1234567": -100,
            "8888888": 0,
            "9999999": 2000
        },
        "candidatos descalificados": ["485781", "878987"],
        "tolerancia": 10
    }

    resultado = encontrar_combinacion(entrada)
    print("Combinación encontrada:", resultado)
