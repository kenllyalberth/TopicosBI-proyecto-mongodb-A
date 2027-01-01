# notebook/connect.py
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Cargar las variables de entorno
load_dotenv()

# Obtener las variables de conexion
MONGO_URI = os.getenv('MONGODB_URI')
DB_NAME = os.getenv('MONGODB_NAME')

# Crear la conexion a MongoDB
client = MongoClient(MONGO_URI)

# Seleccionar la base de datos
db = client[DB_NAME]

# Verificar la conexion
if __name__ == '__main__':
    try:
        client.admin.command('ping')
        print('Conexion exitosa a MongoDB')
        print('Base de datos:', db.name)
    except Exception as e:
        print('Error de conexion:', e)