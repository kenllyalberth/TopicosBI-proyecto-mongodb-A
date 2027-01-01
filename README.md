# Laboratorio 6 · MongoDB y Python

**Tópicos Especiales en Inteligencia de Negocios**

El catálogo de `biblioteca27` reúne **23 fichas de 22 títulos**. La guía registra *Cien años de soledad* dos veces, con campos distintos. El [notebook interactivo](notebook/tutorial_mongodb.ipynb) compara las fichas por autor, categoría y estado de préstamo.

![Ciencia ficción encabeza el catálogo con 7 fichas. Hay 10 fichas con préstamo, 10 sin préstamo y 3 sin dato.](docs/catalogo.png)

Diez de las veinte fichas con estado conocido indican un préstamo. Las tres restantes carecen del campo `prestado`. El campo `disponible` se creó en un ejercicio de actualización y no se usa para calcular este indicador.

## Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
├── .env                        # Solo local, excluido de Git
├── .env.example                # Plantilla de conexión
├── .gitignore
├── requirements.txt
├── README.md
├── data/
│   └── sample_data.json        # 23 fichas iniciales y 4 editores
├── docs/
│   └── catalogo.png            # Gráficos del notebook
├── notebook/
│   ├── connect.py              # Conexión local o Atlas
│   ├── inserts.py              # Carga de la muestra JSON
│   ├── reads.py                # Filtros y búsqueda por ObjectId
│   ├── updates.py              # Actualización, reemplazo y escritura en lote
│   ├── deletes.py              # Eliminaciones en libros_prueba
│   ├── advanced_queries.py     # Operadores, arreglos y paginación
│   ├── indexes_and_perf.py     # Índices y comparación con explain
│   ├── aggregation_examples.py # Agrupación y cruce con editores
│   ├── test_mongodb.py         # Cuatro pruebas del catálogo
│   ├── test_muestra.py         # Dos pruebas de datos y carga
│   └── tutorial_mongodb.ipynb  # Análisis con Pandas y Matplotlib
└── Jenkinsfile                 # Pipeline para Windows
```

## Inicio rápido en Git Bash

Con Python 3.15 y MongoDB local activos, abre la raíz del proyecto en VS Code. El entorno se probó con Python 3.15.2 en Windows 11.

```bash
python -m venv myenv
source myenv/Scripts/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
python notebook/connect.py
python notebook/inserts.py
```

La [muestra JSON](data/sample_data.json) contiene dos listas, `libros` y `editores`. El cargador utiliza `insert_one` e `insert_many` y omite las fichas existentes, incluso después de cambiar el título de *Don Quijote*. Para reproducir la práctica desde cero usa una base exclusiva para el laboratorio.

## Ejercicios de la guía

```bash
python notebook/reads.py
python notebook/updates.py
python notebook/deletes.py
python notebook/advanced_queries.py
python notebook/indexes_and_perf.py
python notebook/aggregation_examples.py
python -m pytest -v
```

- **Actualización.** El reemplazo de *Don Quijote* conserva el identificador y retira las categorías. La escritura en lote deja 8 ejemplares de la nueva edición y 5 de *La ciudad y los perros*.
- **Eliminación.** Los ejemplos se ejecutan exclusivamente en `biblioteca27.libros_prueba` del servidor local.
- **Índices.** Para buscar *Dune*, el recorrido completo examinó 23 fichas y el índice de título examinó una. El ejercicio compara dos planes forzados sobre esta muestra.
- **Agregaciones.** Se combinan las etiquetas de `categorias` y `generos`. El cruce con editores conserva las 19 fichas sin editorial identificada.

Abre el [notebook](notebook/tutorial_mongodb.ipynb), selecciona el kernel de `myenv` y ejecuta las celdas en orden. La inserción de ejemplo usa una colección temporal que se elimina al terminar.

## Conexión opcional a MongoDB Atlas

Guarda la URI del clúster únicamente en `MONGODB_URI_ATLAS` dentro del archivo privado `.env`. Usa un usuario con acceso a la base de práctica y autoriza la IP del equipo en Atlas. Para comprobar la conexión sin cargar datos, ejecuta:

```bash
MONGODB_DESTINO=atlas python notebook/connect.py
```

La selección se limita a ese comando. La plantilla usa `MONGODB_DESTINO=local`, `MONGODB_URI=mongodb://localhost:27017` y `MONGODB_NAME=biblioteca27`. Git excluye `.env` y `myenv/`.

## Integración continua con Jenkins

Configura **Pipeline script from SCM**, selecciona Git, la rama `*/main` y la ruta `Jenkinsfile`. El agente Windows con etiqueta `mongodb-python` necesita Git, Python en `%LOCALAPPDATA%\Python\pythoncore-3.15-64` y la muestra cargada en MongoDB local.

El [Pipeline](Jenkinsfile) descarga el código, crea el entorno, instala las dependencias y ejecuta seis pruebas. Cuatro consultan el catálogo. Las otras dos validan el JSON y repiten la carga y las actualizaciones en una base local temporal que se elimina al finalizar.
