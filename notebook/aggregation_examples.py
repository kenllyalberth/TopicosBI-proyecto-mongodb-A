# 13. Agregaciones
from connect import db

libros = db.libros
orden = {'$sort': {'count': -1, '_id': 1}}

# Cada ficha cuenta una vez, incluso si se repite el título.
autores = [
    {'$group': {'_id': '$autor', 'count': {'$sum': 1}}},
    orden
]

# Unificar las etiquetas de los dos lotes solo durante la consulta.
categorias = [
    {'$set': {'categorias': {'$ifNull': ['$categorias', '$generos', []]}}},
    {'$unwind': '$categorias'},
    {'$group': {'_id': '$categorias', 'count': {'$sum': 1}}},
    orden
]

# Usamos el nombre de la editorial como clave en este catálogo de práctica.
editoriales = [
    {'$set': {'editor_id': '$editorial.nombre'}},
    {'$lookup': {
        'from': 'editores',
        'localField': 'editor_id',
        'foreignField': '_id',
        'as': 'editor_info'
    }},
    {'$unwind': {'path': '$editor_info', 'preserveNullAndEmptyArrays': True}},
    {'$project': {'_id': 0, 'titulo': 1, 'editor_info.nombre': 1}},
    {'$sort': {'titulo': 1}}
]


def preparar_editores():
    for nombre in libros.distinct('editorial.nombre'):
        db.editores.update_one(
            {'_id': nombre}, {'$setOnInsert': {'nombre': nombre}}, upsert=True
        )


if __name__ == '__main__':
    preparar_editores()
    for etiqueta, pipeline in [('Autor', autores), ('Categoría', categorias)]:
        print(etiqueta)
        for fila in libros.aggregate(pipeline):
            print(fila['_id'], fila['count'])

    print('Libros y editoriales')
    fichas = list(libros.aggregate(editoriales))
    for ficha in fichas:
        nombre = ficha.get('editor_info', {}).get('nombre', 'Sin editorial registrada')
        print(ficha['titulo'], '-', nombre)
    print('Fichas conservadas:', len(fichas))
    print('Con editorial:', sum('editor_info' in ficha for ficha in fichas))
