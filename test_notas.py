"""Pruebas unitarias del módulo notas.py (plan PP-T1-01)."""

import math

import pytest

from notas import (
    calcular_promedio,
    estado,
    generar_reporte,
    mejor,
    obtener_estado,
    obtener_mejor_nota,
    promedio,
)


# CP-01: caso normal
def test_promedio_basico():
    assert promedio([3, 4, 5]) == 4


# CP-02: lista vacía
def test_promedio_lista_vacia():
    with pytest.raises(ValueError):
        promedio([])


# CP-03: valor límite exacto
def test_estado_limite():
    assert estado(3.0) == "aprobado"


# CP-04: justo debajo del límite
def test_estado_justo_debajo_del_limite():
    assert estado(2.9) == "reprobado"


# CP-05: todas negativas (antes devolvía 0)
def test_mejor_todas_negativas():
    assert mejor([-5, -2, -9]) == -2


# CP-06: un solo elemento
def test_mejor_un_solo_elemento():
    assert mejor([7]) == 7


# CP-07: un solo elemento en promedio
def test_promedio_un_solo_elemento():
    assert calcular_promedio([4.2]) == pytest.approx(4.2)


# CP-08: promedio con decimales
def test_promedio_con_decimales():
    assert calcular_promedio([2.5, 3.5, 4.0]) == pytest.approx(3.333, 0.001)


# CP-09: NaN no debe devolver None
def test_estado_nan_lanza_error():
    with pytest.raises(ValueError):
        obtener_estado(math.nan)


# CP-10: NaN dentro de la lista
def test_promedio_con_nan_lanza_error():
    with pytest.raises(ValueError):
        calcular_promedio([3.0, math.nan])


# CP-11: tipo inválido
def test_promedio_tipo_invalido():
    with pytest.raises(TypeError):
        calcular_promedio([3, "cuatro", 5])


# CP-12: mejor nota en caso normal
def test_mejor_nota_caso_normal():
    assert obtener_mejor_nota([2.0, 4.8, 3.1]) == 4.8


# CP-13: partición de equivalencia en ambos lados
@pytest.mark.parametrize("nota, esperado", [(0.0, "reprobado"),
                                            (5.0, "aprobado")])
def test_estado_particiones(nota, esperado):
    assert obtener_estado(nota) == esperado


# CP-14: el reporte separa cálculo de impresión
def test_generar_reporte_devuelve_texto():
    assert generar_reporte([3, 4, 5]) == (
        "promedio: 4.00\nestado: aprobado\nmejor: 5"
    )


# CP-15: reporte de un estudiante que reprueba
def test_generar_reporte_reprobado():
    assert "estado: reprobado" in generar_reporte([1.0, 2.0, 2.5])
