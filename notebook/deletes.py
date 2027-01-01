# notebook/deletes.py
from connect import db

# Coleccion temporal para practicar eliminaciones
libros = db.libros_prueba

# Documentos de prueba
docs = [
    {'titulo': 'Algún título', 'stock': 5},
    {'titulo': 'Libro A', 'stock': 0},
    {'titulo': 'Libro B', 'stock': 0},
    {'titulo': 'Libro C', 'stock': 3}
]

# Ejecutar únicamente sobre la colección de práctica local.
if __name__ == '__main__':
    if db.client.address != ('localhost', 27017) or libros.full_name != 'biblioteca27.libros_prueba':
        raise RuntimeError('Revisa la conexión de práctica local.')

    # Permitir retomar la práctica después de las eliminaciones anteriores.
    actuales = list(libros.find({}, {'_id': 0}))
    if any(doc not in docs for doc in actuales) or len(actuales) > len(docs):
        raise RuntimeError('Hay documentos ajenos al ejercicio. Se cancela el borrado.')
    if not actuales:
        libros.insert_many([doc.copy() for doc in docs])

    print('Documentos de prueba:', libros.count_documents({}))
    res = libros.delete_one({'titulo': 'Algún título'})
    print('Eliminación individual:', res.deleted_count)

    res2 = libros.delete_many({'stock': {'$lte': 0}})
    print('Eliminados sin stock:', res2.deleted_count)

    # Solo debe quedar el Libro C antes de vaciar la colección temporal.
    if list(libros.find({}, {'_id': 0})) != [docs[-1]]:
        raise RuntimeError('Se esperaba únicamente el Libro C.')
    res3 = libros.delete_many({})
    print('Eliminados al vaciar la colección:', res3.deleted_count)
    print('Documentos restantes:', libros.count_documents({}))
    print('Libros originales:', db.libros.count_documents({}))
