import bcrypt
def hash_password(password):
        password_bytes=password.encode()
        hashed_password=bcrypt.hashpw(
          password_bytes,
          bcrypt.gensalt()
        )
        return hashed_password
def verify_password(password,hashed_password):
        password_bytes=password.encode()
        is_correct=bcrypt.checkpw(
                password_bytes,
                hashed_password.encode()
        )
        return is_correct