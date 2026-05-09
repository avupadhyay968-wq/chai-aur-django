import bcrypt

class Hash():
    def bcrypt(self, password: str):
        encoded = password.encode("utf-8")
        if len(encoded) > 72:
            raise ValueError("Password must be 72 bytes or fewer when encoded as UTF-8 for bcrypt hashing.")
        hashed = bcrypt.hashpw(encoded, bcrypt.gensalt())
        return hashed.decode("utf-8")
    
    def verify(self, plain_password: str, hashed_password: str):
        return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode("utf-8"))
    