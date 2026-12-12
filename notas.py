"""Módulo para calcular estadísticas básicas de notas de estudiantes.

Se aprueba con una nota de 3.0 o más.
"""

import math

NOTA_APROBATORIA = 3.0


def validar_notas(notas):
    """Verifica que la lista de notas sea válida.

    Args:
        notas: lista de números.

    Raises:
        ValueError: si la lista está vacía o alguna nota es NaN.
        TypeError: si algún elemento no es numérico.
    """
    if not notas:
        raise ValueError("La lista de notas no puede estar vacía")
    for nota in notas:
        validar_nota(nota)


def validar_nota(nota):
    """Verifica que una nota sea un número válido.

    Args:
        nota: número a validar.

    Raises:
        TypeError: si la nota no es numérica (int o float).
        ValueError: si la nota es NaN.
    """
    if isinstance(nota, bool) or not isinstance(nota, (int, float)):
        raise TypeError(f"La nota debe ser numérica, se recibió: {nota!r}")
    if math.isnan(nota):
        raise ValueError("La nota no puede ser NaN")


def calcular_promedio(notas):
    """Calcula el promedio aritmético de una lista de notas.

    Args:
        notas: lista de números.

    Returns:
        El promedio como float.

    Raises:
        ValueError: si la lista está vacía o tiene notas inválidas.
        TypeError: si alguna nota no es numérica.
    """
    validar_notas(notas)
    return sum(notas) / len(notas)


def obtener_estado(nota):
    """Indica si una nota es aprobatoria.

    Args:
        nota: número.

    Returns:
        "aprobado" si la nota es mayor o igual a 3.0;
        "reprobado" en caso contrario.

    Raises:
        ValueError: si la nota es NaN.
        TypeError: si la nota no es numérica.
    """
    validar_nota(nota)
    if nota >= NOTA_APROBATORIA:
        return "aprobado"
    return "reprobado"


def obtener_mejor_nota(notas):
    """Devuelve la nota más alta de la lista.

    Args:
        notas: lista de números.

    Returns:
        La nota máxima.

    Raises:
        ValueError: si la lista está vacía o tiene notas inválidas.
        TypeError: si alguna nota no es numérica.
    """
    validar_notas(notas)
    return max(notas)


def generar_reporte(notas):
    """Construye el texto del reporte sin imprimirlo.

    Args:
        notas: lista de números.

    Returns:
        Cadena con promedio, estado y mejor nota, una por línea.
    """
    promedio_notas = calcular_promedio(notas)
    return (
        f"promedio: {promedio_notas:.2f}\n"
        f"estado: {obtener_estado(promedio_notas)}\n"
        f"mejor: {obtener_mejor_nota(notas)}"
    )


def imprimir_reporte(notas):
    """Imprime en pantalla el reporte de las notas."""
    print(generar_reporte(notas))


# Alias para mantener compatibilidad con el código y las pruebas originales.
promedio = calcular_promedio
estado = obtener_estado
mejor = obtener_mejor_nota
reporte = imprimir_reporte
