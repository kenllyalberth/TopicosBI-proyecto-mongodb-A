# Laboratorio 6 · MongoDB con Python

**Tópicos Especiales en Inteligencia de Negocios**

El proyecto usa PyMongo para gestionar el catálogo de la biblioteca `biblioteca27`. Incluye operaciones CRUD, consultas, índices y agregaciones. El [notebook interactivo](notebook/tutorial_mongodb.ipynb) analiza las 23 fichas del catálogo y presenta gráficos de categorías y préstamos.

## Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
├── .env                       # Configuración privada local
├── .env.example               # Plantilla de conexión
├── .gitignore
├── requirements.txt           # Dependencias de Python
├── README.md
├── notebook/
│   ├── connect.py             # Conexión a MongoDB
│   ├── inserts.py             # Inserción individual y múltiple
│   ├── reads.py               # Consultas por autor, año e identificador
│   ├── updates.py             # Actualización, reemplazo y operaciones en lote
│   ├── deletes.py             # Eliminaciones en libros_prueba
│   ├── advanced_queries.py    # Filtros, arreglos, ordenamiento y paginación
│   ├── aggregation_examples.py # Agrupaciones y cruce con editores
│   ├── indexes_and_perf.py    # Índices y comparación de planes de consulta
│   ├── test_mongodb.py        # Cuatro pruebas de integración con pytest
│   └── tutorial_mongodb.ipynb # Análisis y visualizaciones con Pandas
└── Jenkinsfile                # Descarga del código, instalación y pruebas
```

El archivo `.env` y el entorno virtual `myenv/` se crean en el equipo de cada usuario. Git los excluye del repositorio.

## Inicio rápido en Windows

Con Python 3.15 y MongoDB local en ejecución, abre Git Bash en la raíz del proyecto. El laboratorio se probó con Python 3.15.2.

### 1. Preparar el entorno

```bash
python -m venv myenv
source myenv/Scripts/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Comprueba que `.env` contenga estos valores para la conexión local.

```dotenv
MONGODB_URI=mongodb://localhost:27017
MONGODB_NAME=biblioteca27
```

### 2. Cargar el catálogo y consultar los datos

Usa una base de práctica vacía para la carga inicial. Si ya trabajaste con los 23 registros y reemplazaste *Don Quijote* por su nueva edición, omite `inserts.py` para evitar que se vuelva a insertar el título anterior.

```bash
python notebook/connect.py
python notebook/inserts.py
python notebook/reads.py
python notebook/aggregation_examples.py
```

La carga inicial crea 23 fichas de 22 títulos distintos. El script de agregaciones prepara la colección `editores`. Para explorar los resultados, abre [tutorial_mongodb.ipynb](notebook/tutorial_mongodb.ipynb) en VS Code, selecciona el kernel de `myenv` y ejecuta las celdas en orden.

### 3. Ejecutar las pruebas

```bash
python -m pytest -v
```

Las cuatro pruebas verifican la conexión, la existencia de la colección `libros`, el total de 23 fichas y los dos registros de Gabriel García Márquez. El [Jenkinsfile](Jenkinsfile) ejecuta las pruebas en el agente de Windows con la etiqueta `mongodb-python`.
