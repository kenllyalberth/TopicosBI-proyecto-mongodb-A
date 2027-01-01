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
