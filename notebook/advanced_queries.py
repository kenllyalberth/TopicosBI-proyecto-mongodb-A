# 9. Consultas con operadores lógicos
from connect import db

libros = db.libros


def mostrar(nombre, filtro, coleccion=libros):
    campos = {'_id': 0, 'titulo': 1, 'anio': 1}
    filas = list(coleccion.find(filtro, campos).sort('titulo', 1))
    print(f'{nombre}: {len(filas)} documentos')
    print(', '.join(fila['titulo'] for fila in filas))


if __name__ == '__main__':
    mostrar('AND implícito', {'autor': 'Cervantes', 'anio': {'$lte': 1615}})
    mostrar('OR', {'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]})
    mostrar('NOT', {'anio': {'$not': {'$gte': 2000}}})
    # Un documento sin stock también cumple este NOR si su año es válido.
    mostrar('NOR', {'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}]})

    # 10. Arreglos y documentos embebidos
    todas = {'categorias': {'$all': ['novela', 'historia']}}
    resena = {'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}}
    editor = {'editor.nombre': 'Santillana'}
    mostrar('Novela e historia', todas)
    mostrar('Dos categorías', {'categorias': {'$size': 2}})
    mostrar('Reseñas de Juan con al menos cuatro puntos', resena)
    mostrar('Editor Santillana', editor)
    mostrar('Títulos que comienzan por La', {'titulo': {'$regex': '^La', '$options': 'i'}})

    # En el segundo lote los campos se llaman generos y editorial.
    mostrar('Dos géneros', {'generos': {'$size': 2}})
    mostrar('Editorial Sudamericana', {'editorial.nombre': 'Sudamericana'})

    # Ejemplos de la guía en memoria del servidor, sin insertar en libros.
    # El segundo documento demuestra que usuario y puntos deben coincidir
    # en una misma reseña para cumplir $elemMatch.
    ejemplos = [
        {'titulo': 'X', 'categorias': ['novela', 'historia'],
         'reseñas': [{'usuario': 'juan', 'puntos': 5}],
         'editor': {'nombre': 'Santillana'}},
        {'titulo': 'Y', 'categorias': ['novela'],
         'reseñas': [{'usuario': 'juan', 'puntos': 2}, {'usuario': 'ana', 'puntos': 5}]}
    ]
    for filtro in (todas, resena, editor):
        resultados = db.aggregate([{'$documents': ejemplos}, {'$match': filtro}])
        print('Ejemplo de la guía:', [fila['titulo'] for fila in resultados])

    # 11. Ordenamiento, saltos, límites y conteo
    # El _id desempata libros del mismo año para mantener un orden estable.
    orden = [('anio', -1), ('_id', 1)]
    pagina = libros.find({}, {'titulo': 1, 'anio': 1}).sort(orden).skip(2).limit(5)
    print('Posiciones 3 a 7 por año descendente')
    for doc in pagina:
        print(doc['titulo'], doc['anio'])

    cantidad = libros.count_documents({'anio': {'$gte': 1900}})
    print('Fichas publicadas desde 1900:', cantidad)
