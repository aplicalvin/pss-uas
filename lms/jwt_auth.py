from ninja.security import HttpBearer
from django.contrib.auth import get_user_model
from jwt import ExpiredSignatureError, InvalidTokenError

from .auth_utils import decode_access_token

User = get_user_model()


class JWTAuth(HttpBearer):
    def authenticate(self, request, token):
        try:
            payload = decode_access_token(token)
            user = User.objects.get(id=payload.get("user_id"))
            return user
        except (ExpiredSignatureError, InvalidTokenError, User.DoesNotExist):
            return None

#from ninja.security import HttpBearer
#from .auth_utils import jwt
#from django.conf import settings

#class JWTAuth(HttpBearer):
#    def authenticate(self, request, token):
#        try:
#            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
#            request.user_role = payload["role"]
#            return payload
#        except:
#            return None
