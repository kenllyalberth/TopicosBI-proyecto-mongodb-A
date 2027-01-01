# notebook/inserts.py
from connect import db

# Seleccionar la coleccion libros
libros = db.libros

# Crear un documento
libro = {
    'titulo': 'Cien años de soledad',
    'autor': 'Gabriel García Márquez',
    'anio': 1967,
    'categorias': ['novela', 'realismo mágico'],
    'stock': 4
}

# Insertar el primer libro si falta su ficha inicial
if not libros.find_one({'titulo': libro['titulo'], 'categorias': libro['categorias']}):
    res = libros.insert_one(libro)
    print('InsertOne id:', res.inserted_id)

docs = [
    {
        'titulo': 'Don Quijote',
        'autor': 'Cervantes',
        'anio': 1605,
        'categorias': ['clásico'],
        'stock': 2
    },
    {
        'titulo': 'La ciudad y los perros',
        'autor': 'Mario Vargas Llosa',
        'anio': 1963,
        'categorias': ['novela'],
        'stock': 3
    },
]

def insertar_pendientes(lote, campo):
    pendientes = []
    for ficha in lote:
        filtro = {'titulo': ficha['titulo'], 'autor': ficha['autor'],
                  'anio': ficha['anio'], campo: ficha[campo]}
        if not libros.find_one(filtro, {'_id': 1}):
            pendientes.append(ficha)
    if pendientes:
        resultado = libros.insert_many(pendientes)
        print('InsertMany ids:', resultado.inserted_ids)
    print('Libros nuevos en este lote:', len(pendientes))

insertar_pendientes(docs, 'categorias')

# Los 20 libros adicionales de la guía usan generos en lugar de categorias.
libros_nuevos = [
    {
        "titulo": "1984",
        "autor": "George Orwell",
        "anio": 1949,
        "generos": ["distopía", "ciencia ficción", "política"],
        "prestado": True,
        "editorial": {"nombre": "Secker & Warburg", "pais": "Reino Unido"}
    },
    {
        "titulo": "Fahrenheit 451",
        "autor": "Ray Bradbury",
        "anio": 1953,
        "generos": ["ciencia ficción", "distopía"],
        "prestado": False,
        "editorial": {"nombre": "Ballantine Books", "pais": "EE.UU."}
    },
    {
        "titulo": "El nombre del viento",
        "autor": "Patrick Rothfuss",
        "anio": 2007,
        "generos": ["fantasía", "aventura"],
        "prestado": True
    },
    {
        "titulo": "Dune",
        "autor": "Frank Herbert",
        "anio": 1965,
        "generos": ["ciencia ficción", "política", "religión"],
        "prestado": False,
        "editorial": {"nombre": "Chilton Books", "pais": "EE.UU."}
    },
    {
        "titulo": "Orgullo y prejuicio",
        "autor": "Jane Austen",
        "anio": 1813,
        "generos": ["romance", "clásico"],
        "prestado": False
    },
    {
        "titulo": "El resplandor",
        "autor": "Stephen King",
        "anio": 1977,
        "generos": ["terror", "suspense"],
        "prestado": True
    },
    {
        "titulo": "Neuromante",
        "autor": "William Gibson",
        "anio": 1984,
        "generos": ["ciencia ficción", "ciberpunk"],
        "prestado": False
    },
    {
        "titulo": "Crónicas marcianas",
        "autor": "Ray Bradbury",
        "anio": 1950,
        "generos": ["ciencia ficción", "cuentos"],
        "prestado": True
    },
    {
        "titulo": "Cien años de soledad",
        "autor": "Gabriel García Márquez",
        "anio": 1967,
        "generos": ["realismo mágico", "novela"],
        "prestado": False,
        "editorial": {"nombre": "Sudamericana", "pais": "Argentina"}
    },
    {
        "titulo": "El código Da Vinci",
        "autor": "Dan Brown",
        "anio": 2003,
        "generos": ["misterio", "thriller"],
        "prestado": True
    },
    {
        "titulo": "Matar un ruiseñor",
        "autor": "Harper Lee",
        "anio": 1960,
        "generos": ["drama", "clásico"],
        "prestado": False
    },
    {
        "titulo": "La ladrona de libros",
        "autor": "Markus Zusak",
        "anio": 2005,
        "generos": ["histórica", "drama"],
        "prestado": True
    },
    {
        "titulo": "Fundación",
        "autor": "Isaac Asimov",
        "anio": 1951,
        "generos": ["ciencia ficción", "space opera"],
        "prestado": False
    },
    {
        "titulo": "El hobbit",
        "autor": "J.R.R. Tolkien",
        "anio": 1937,
        "generos": ["fantasía", "aventura"],
        "prestado": True
    },
    {
        "titulo": "Rebelión en la granja",
        "autor": "George Orwell",
        "anio": 1945,
        "generos": ["satira", "política", "clásico"],
        "prestado": False
    },
    {
        "titulo": "El perfume",
        "autor": "Patrick Süskind",
        "anio": 1985,
        "generos": ["histórica", "drama", "misterio"],
        "prestado": True
    },
    {
        "titulo": "Sapiens: De animales a dioses",
        "autor": "Yuval Noah Harari",
        "anio": 2011,
        "generos": ["ensayo", "historia", "no ficción"],
        "prestado": False
    },
    {
        "titulo": "El alquimista",
        "autor": "Paulo Coelho",
        "anio": 1988,
        "generos": ["filosófica", "aventura"],
        "prestado": True
    },
    {
        "titulo": "Blade Runner (¿Sueñan los androides con ovejas eléctricas?)",
        "autor": "Philip K. Dick",
        "anio": 1968,
        "generos": ["ciencia ficción", "filosófica"],
        "prestado": False
    },
    {
        "titulo": "Cumbres borrascosas",
        "autor": "Emily Brontë",
        "anio": 1847,
        "generos": ["romance", "gótico", "clásico"],
        "prestado": True
    }
]

insertar_pendientes(libros_nuevos, 'generos')
print('Total de documentos:', libros.count_documents({}))
print('Títulos distintos:', len(libros.distinct('titulo')))
