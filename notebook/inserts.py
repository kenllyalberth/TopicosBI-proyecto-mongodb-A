"""Carga inicial de libros y editores a partir de los datos de la guía."""
import json
from pathlib import Path

from connect import db

ARCHIVO = Path(__file__).resolve().parents[1] / 'data' / 'sample_data.json'


def leer_muestra():
    return json.loads(ARCHIVO.read_text(encoding='utf-8'))


def cargar(base):
    datos = leer_muestra()
    libros = base.libros
    # El título se repite en dos fichas. El tipo de clasificación las distingue.
    pendientes = []
    for libro in datos['libros']:
        filtro = {campo: libro[campo] for campo in ('titulo', 'autor', 'anio')}
        if libro['titulo'] == 'Don Quijote':
            # El apartado 7 sustituye el título y retira la clasificación.
            filtro['titulo'] = {'$in': ['Don Quijote', 'Don Quijote — edición nueva']}
        else:
            campo = 'categorias' if 'categorias' in libro else 'generos'
            filtro[campo] = {'$exists': True}
        if libros.find_one(filtro, {'_id': 1}) is None:
            pendientes.append(libro)

    editores = [e for e in datos['editores']
                if base.editores.find_one({'_id': e['_id']}) is None]
    if editores:
        base.editores.insert_many(editores)
    if pendientes:
        libros.insert_one(pendientes[0])
        if len(pendientes) > 1:
            libros.insert_many(pendientes[1:])
    return len(pendientes), len(editores)


if __name__ == '__main__':
    nuevos, editoriales = cargar(db)
    print('Fichas añadidas:', nuevos, '· Editores añadidos:', editoriales)
    print('Total de documentos:', db.libros.count_documents({}))
    print('Títulos distintos:', len(db.libros.distinct('titulo')))
