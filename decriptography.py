import os
from cryptography.fernet import Fernet


def load_key():
    return open("secret.key", "rb").read()

def decrypt_file(file_path, key):
    fernet = Fernet(key)
    with open(file_path, "rb") as encrypted_file:
        encrypted = encrypted_file.read()
    decrypted = fernet.decrypt(encrypted)
    with open(file_path, "wb") as decrypted_file:
        decrypted_file.write(decrypted)

def find_files(directory):
    list = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file != "secret.key" and file != "ransonware.py" and file != "ransom_note.txt" and file != "decriptography.py":
                list.append(os.path.join(root, file))
    return list

def main():
    key = load_key()
    files = find_files(".")
    for file in files:
        decrypt_file(file, key)

if __name__ == "__main__":
    main()