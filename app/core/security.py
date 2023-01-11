def hash_password(password: str) -> str:
    return password + 'hashed'

def check_password(plain: str, hashed: str) -> bool:
    return plain + 'hashed' == hashed
