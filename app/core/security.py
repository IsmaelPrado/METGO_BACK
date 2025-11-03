# app/core/security.py
from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt

# Configuración JWT
SECRET_KEY = "iwoejqwknjft218976eDWQMCDBCWEP21"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# Passlib bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
MAX_BCRYPT_BYTES = 72

def truncate_password(password: str) -> str:
    """
    Trunca la contraseña a 72 bytes para bcrypt.
    """
    encoded = password.encode("utf-8")
    if len(encoded) <= MAX_BCRYPT_BYTES:
        return password
    truncated = encoded[:MAX_BCRYPT_BYTES]
    return truncated.decode("utf-8", errors="ignore")  # ignorar caracteres incompletos

def get_password_hash(password: str) -> str:
    safe_password = truncate_password(password)
    return pwd_context.hash(safe_password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica la contraseña con bcrypt.
    """
    safe_password = truncate_password(plain_password)
    return pwd_context.verify(safe_password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """
    Genera un JWT.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_access_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.JWTError:
        return None
