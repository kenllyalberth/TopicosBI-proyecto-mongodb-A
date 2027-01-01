"""Conexión local por defecto. Atlas requiere una selección explícita."""
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv(Path(__file__).resolve().parents[1] / '.env')
destino = os.getenv('MONGODB_DESTINO', 'local').strip().lower()
if destino not in ('local', 'atlas'):
    raise SystemExit('MONGODB_DESTINO debe ser local o atlas.')
variable = 'MONGODB_URI_ATLAS' if destino == 'atlas' else 'MONGODB_URI'
uri = os.getenv(variable, '').strip()
if not uri or '<' in uri:
    raise SystemExit(f'Completa {variable} en el archivo privado .env.')
nombre = os.getenv('MONGODB_NAME', 'biblioteca27')

try:
    client = MongoClient(uri, serverSelectionTimeoutMS=8000, connectTimeoutMS=8000)
    db = client[nombre]
    if __name__ == '__main__':
        client.admin.command('ping')
        print('Conexión verificada:', destino, '· Base seleccionada:', db.name)
except (PyMongoError, ValueError) as error:
    raise SystemExit(f'Conexión {destino} fallida ({type(error).__name__}). '
                     'Revisa la URI y el acceso a la red.') from None
