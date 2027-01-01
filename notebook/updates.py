"""Aplicar los cambios del apartado 7 a las fichas de la guía."""
from pymongo import UpdateOne

from connect import db


def actualizar(base):
    libros = base.libros
    original = {'titulo': 'Don Quijote', 'autor': 'Cervantes', 'anio': 1605}
    nuevo = {**original, 'titulo': 'Don Quijote — edición nueva'}
    if libros.count_documents(original) + libros.count_documents(nuevo) != 1:
        raise ValueError('Se esperaba una sola ficha de Don Quijote.')

    # El filtro de stock impide incrementar de nuevo si se reanuda el ejercicio.
    res = libros.update_one({**original, 'stock': 2}, {'$inc': {'stock': 1}})
    print('Incrementos:', res.modified_count)

    # La guía añade disponible antes de reemplazar el documento de Cervantes.
    # Esta bandera didáctica no se usa para calcular el estado del préstamo.
    res = libros.update_many(
        {'titulo': {'$ne': nuevo['titulo']}, 'disponible': {'$exists': False}},
        {'$set': {'disponible': True}}
    )
    print('Fichas con campo nuevo:', res.modified_count)

    res = libros.replace_one(original, nuevo)
    print('Reemplazos:', res.modified_count)

    operaciones = [
        UpdateOne({'titulo': 'La ciudad y los perros'}, {'$set': {'stock': 5}}),
        UpdateOne(nuevo, {'$set': {'stock': 8}})
    ]
    lote = libros.bulk_write(operaciones)
    print('Lote · coincidencias:', lote.matched_count, '· cambios:', lote.modified_count)


if __name__ == '__main__':
    actualizar(db)
