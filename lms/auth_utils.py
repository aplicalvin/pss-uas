import jwt
from datetime import datetime, timedelta
from django.conf import settings


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(
        minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )
    return encoded_jwt


def decode_access_token(token: str):
    return jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM],
    )
    
#import jwt
#from datetime import datetime, timedelta
#from django.conf import settings

#JWT_ALGORITHM = "HS256"
#JWT_EXPIRE_MINUTES = 15

#def create_jwt(user):
 #   payload = {
  #      "user_id": user.id,
   #     "username": user.username,
    #    "role": user.role,
     #   "exp": datetime.utcnow() + timedelta(minutes=JWT_EXPIRE_MINUTES),
      #  "iat": datetime.utcnow(),
    #}
    #return jwt.encode(payload, settings.SECRET_KEY, algorithm=JWT_ALGORITHM)


