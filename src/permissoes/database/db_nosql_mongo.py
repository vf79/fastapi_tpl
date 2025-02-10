import motor.motor_asyncio

from permissoes.config import settings

# Credenciais de acesso
USER = settings.MONGO_USER
PASSWORD = settings.MONGO_PASS
HOST = settings.MONGO_HOST
PORT = settings.MONGO_PORT
DATABASE_NAME = settings.MONGO_DBNAME

MONGODB_URL = f"mongodb://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE_NAME}?authSource={DATABASE_NAME}"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGODB_URL)
db = client[DATABASE_NAME]
