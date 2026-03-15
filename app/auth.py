from jose import JWTError,jwt
from passlib.context import CryptoContext

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

pwd_context = CryptoContext(schemas=["bcrypt"])

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)

def create_token(data):
    return jwt.encode(data, SECRET_KEY, algorithm = ALGORITHM)