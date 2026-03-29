from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes

def generate_key(password):
    salt = b'secure_salt'
    key = PBKDF2(password, salt, dkLen=32)
    return key