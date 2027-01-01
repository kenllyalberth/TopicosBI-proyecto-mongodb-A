# notebook/updates.py
from connect import db
from pymongo import UpdateOne

libros = db.libros

# update_one: aumentar stock en 1 para un titulo
# res = libros.update_one(
#     {'titulo': 'Don Quijote'},
#     {'$inc': {'stock': 1}}
# )

# print(res.matched_count, res.modified_count)

# update_many: agregar campo disponible a todos los documentos
# res2 = libros.update_many(
#     {},
#     {'$set': {'disponible': True}}
# )

# print(res2.matched_count, res2.modified_count)

# replace_one: reemplazar documento completo
# nuevo = {
#     'titulo': 'Don Quijote — edición nueva',
#     'autor': 'Cervantes',
#     'anio': 1605
# }

# res3 = libros.replace_one(
#     {'titulo': 'Don Quijote'},
#     nuevo
# )

# print(res3.matched_count, res3.modified_count)

# Bulk write (varios updates)
operations = [
    UpdateOne(
        {'titulo': 'La ciudad y los perros'},
        {'$set': {'stock': 5}}
    ),
    UpdateOne(
        {'titulo': 'Don Quijote — edición nueva'},
        {'$set': {'stock': 8}}
    ),
]

resultado = libros.bulk_write(operations)

print(resultado.matched_count, resultado.modified_count)
