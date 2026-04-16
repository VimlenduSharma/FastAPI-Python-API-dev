from passlib.context import CryptContext
#tell passlib which hashing algo. we have to use like bcrypt
pwd_context = CryptContext(schemes = ['bcrypt'], deprecated = "auto")

#function for hashing the user password
def hash(password: str):
    return pwd_context.hash(password)

#fn. responsible for responds before comparing the two hashes, 
# or going to take the raw password(password attempt), and going to hash it for us and then compare it to the hash in the database.

def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password) 