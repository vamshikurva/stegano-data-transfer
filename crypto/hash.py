import hashlib

def generate_hash(data):
    return hashlib.sha256(data).hexdigest()

def verify_hash(data, hash_value):
    return generate_hash(data) == hash_value