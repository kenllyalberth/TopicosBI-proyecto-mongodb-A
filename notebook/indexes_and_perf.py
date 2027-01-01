# 12. Índices y rendimiento
from connect import db

libros = db.libros


def comparar(plan):
    consulta = libros.find({'titulo': 'Dune'}, {'titulo': 1})
    datos = consulta.hint(plan).explain()['executionStats']
    print(plan, 'Resultados:', datos['nReturned'],
          'Documentos examinados:', datos['totalDocsExamined'],
          'Claves examinadas:', datos['totalKeysExamined'])
    return datos['nReturned']


if __name__ == '__main__':
    previos = libros.index_information()
    simple = libros.create_index('titulo')
    try:
        libros.create_index([('autor', 1), ('anio', -1)])
        libros.create_index('categorias')
        # Los libros sin ISBN no participan en el índice único.
        libros.create_index('isbn', unique=True, sparse=True)

        # Forzar los dos planes permite comparar la misma consulta.
        sin_indice = comparar([('$natural', 1)])
        con_indice = comparar(simple)
        if sin_indice != con_indice:
            raise RuntimeError('Los planes no devolvieron la misma cantidad de libros.')
    finally:
        # Retirar solo el índice simple creado durante esta ejecución.
        if simple not in previos:
            libros.drop_index(simple)

    for nombre, datos in libros.index_information().items():
        print(nombre, datos['key'])
