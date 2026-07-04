from core.security import hash_password,create_access_token,create_refresh_token,verify_password,crypt_tokens
from domain.exceptions.user import UserAlreadyExists,UserNotFound,InvalidPassword,InvalidCredentials,NoPermission
class UserLoginCase:
       def __init__(self,repository):
           self.repository = repository
       def execute(self, form):
               existing_user = self.repository.comprobate_username(form.username)
               if not existing_user:
                   raise UserNotFound()
               if not verify_password(form.password,existing_user.password):
                   raise InvalidPassword()
               access_token = create_access_token({"sub":existing_user.username, "role":existing_user.role})
               refresh_token = create_refresh_token({"sub":existing_user.username, "role":existing_user.role})
               crypt = crypt_tokens(access_token,refresh_token)
               return crypt
       def get_me(self,user):
              existing_user = self.repository.comprobate_username(user.username)
              if not existing_user:
                  raise UserNotFound()
              return existing_user 