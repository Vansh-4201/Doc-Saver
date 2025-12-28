from datetime import datetime, timedelta
from typing import Optional


from jose import jwt, JWTError, ExpiredSignatureError


from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError



from jose import JWTError, jwt



# password_hasher = PasswordHasher(
#     time_cost=2,       # amount of computation
#     memory_cost=102400,# amount of memory
#     parallelism=8,     # number of parallel threads
#     hash_len=32,       # length of the hash
#     salt_len=16        # length of random salt
# )
password_hasher = PasswordHasher()

def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    try:
        return password_hasher.verify(hashed_password, plain_password)
    except VerifyMismatchError:
        return False
    
    
    
    
    
SECRET_KEY = "whythefuckshewouldleavemelikeididntmatter"
ALGORITHM = "HS256"




ACCESS_TOKEN_EXPIRE_MINUTES = 30  # Token validity duration


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None)-> str:
    to_encode = data.copy()
    
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode,
                             SECRET_KEY,
                             algorithm=ALGORITHM)
    
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except ExpiredSignatureError:
        print("❌ TOKEN EXPIRED")
        return {}
    except JWTError as e:
        print("❌ JWT ERROR:", str(e))
        return {}
