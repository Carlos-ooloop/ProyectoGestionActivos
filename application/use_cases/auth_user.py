from core.security import token_auth,decrypt_sub_bearer_token
from domain.exceptions.user import NoPermission,UserAlreadyExists,UserNotFound,InvalidCredentials,InvalidPassword
from jose import JWTError

class AuthUserCase:
    def __init__(self,repository):
        self.repository = repository
    def execute(self, token):
       if not token:
           raise  NoPermission()
       try:
        username = decrypt_sub_bearer_token(token)
        if  username == None :
           raise InvalidCredentials()
       except JWTError:
           raise InvalidCredentials()
       user = self.repository.comprobate_username(username)
       if not user:
          raise UserNotFound()
       return user