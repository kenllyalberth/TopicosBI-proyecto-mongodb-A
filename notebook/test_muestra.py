"""Verifica el JSON y reproduce los ejercicios sin escribir en el catálogo."""
from uuid import uuid4

import pytest

from connect import client, destino
from inserts import cargar, leer_muestra
from updates import actualizar


def test_muestra_y_referencias():
    datos = leer_muestra()
    libros = datos['libros']
    nombres = {e['_id'] for e in datos['editores']}
    assert len(libros) == 23
    assert len({libro['titulo'] for libro in libros}) == 22
    assert len(nombres) == len(datos['editores']) == 4
    assert nombres == {x['editorial']['nombre'] for x in libros if 'editorial' in x}
    assert all(isinstance(x['anio'], int) and x['autor'] for x in libros)


def test_carga_repetida_y_actualizacion():
    if destino != 'local' or client.address not in [('localhost', 27017), ('127.0.0.1', 27017)]:
        pytest.skip('La prueba de escritura solo utiliza MongoDB local.')
    # Una base distinta por ejecución evita mezclar pruebas simultáneas.
    prueba = client['lab6_test_' + uuid4().hex]
    prueba.create_collection('libros')
    try:
        assert cargar(prueba) == (23, 4)
        assert cargar(prueba) == (0, 0)
        actualizar(prueba)
        fichas = list(prueba.libros.find().sort('_id'))
        assert len(fichas) == 23
        assert prueba.libros.find_one({'titulo': 'Don Quijote — edición nueva'})['stock'] == 8
        assert prueba.libros.find_one({'titulo': 'La ciudad y los perros'})['stock'] == 5
        assert cargar(prueba) == (0, 0)
        actualizar(prueba)
        assert fichas == list(prueba.libros.find().sort('_id'))
        assert prueba.editores.count_documents({}) == 4
    finally:
        client.drop_database(prueba.name)
