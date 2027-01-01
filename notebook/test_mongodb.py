# notebook/test_mongodb.py
from connect import db, client


# Prueba 1: verificar conexion a MongoDB
def test_conexion():
    resultado = client.admin.command('ping')
    assert resultado['ok'] == 1


# Prueba 2: verificar existencia de la coleccion libros
def test_coleccion_libros():
    assert 'libros' in db.list_collection_names()


# Prueba 3: verificar cantidad de documentos
def test_cantidad_libros():
    cantidad = db.libros.count_documents({})
    assert cantidad == 23


# Prueba 4: verificar consulta por autor
def test_busqueda_autor():
    cantidad = db.libros.count_documents({
        'autor': 'Gabriel García Márquez'
    })
    assert cantidad == 2