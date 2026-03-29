from utils.keygen import generate_key
from crypto.encrypt import encrypt, decrypt
from crypto.hash import generate_hash, verify_hash
from utils.compression import compress, decompress
from stego.encode import encode
from stego.decode import decode

def main():
    print("1. Encode\n2. Decode")
    choice = input("Enter choice: ")

    password = input("Enter password: ")
    key = generate_key(password)

    if choice == '1':
        msg = input("Enter message: ").encode()

        compressed = compress(msg)
        hash_val = generate_hash(compressed).encode()

        final_data = compressed + b'||' + hash_val

        encrypted = encrypt(final_data, key)

        encode("assets/input.png", "assets/output.png", encrypted)
        print("✅ Data secured and hidden!")

    elif choice == '2':
        extracted = decode("assets/output.png")

        decrypted = decrypt(extracted, key)

        compressed, hash_val = decrypted.split(b'||')

        if verify_hash(compressed, hash_val.decode()):
            original = decompress(compressed)
            print("✅ Message:", original.decode())
        else:
            print("❌ Data integrity failed!")

if __name__ == "__main__":
    main()