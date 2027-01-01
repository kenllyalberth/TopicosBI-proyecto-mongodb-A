# notebook/reads.py
from connect import db
from bson.objectid import ObjectId

libros = db.libros

# Encontrar todos los documentos
for doc in libros.find():
    print(doc)

# Filtrar por autor
print("\n--- LIBROS DE GABRIEL GARCÍA MÁRQUEZ ---")

for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc)

# Operadores de comparacion
# Mayor o igual a 1950
print("\n--- LIBROS PUBLICADOS DESDE 1950 ---")

for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc)

# Buscar por ObjectId
print("\n--- BUSQUEDA POR OBJECTID ---")

_example_id = ObjectId('6b37019cb32f6121a5f11394')

documento = libros.find_one({'_id': _example_id})

print(documento)