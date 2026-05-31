from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from hashlib import sha256
from getpass import getpass
import os


# Membuat key AES-256 dari password
def generate_key(password):
    return sha256(password.encode()).digest()


# Enkripsi file
def encrypt_file(input_file, output_file, password):
    try:
        key = generate_key(password)

        with open(input_file, "rb") as file:
            plaintext = file.read()

        iv = get_random_bytes(16)

        cipher = AES.new(key, AES.MODE_CBC, iv)

        ciphertext = cipher.encrypt(
            pad(plaintext, AES.block_size)
        )

        with open(output_file, "wb") as file:
            file.write(iv + ciphertext)

        print("\n[✓] File berhasil dienkripsi")
        print(f"Output : {output_file}")

    except Exception as e:
        print(f"\n[!] Error: {e}")


# Dekripsi file
def decrypt_file(input_file, output_file, password):
    try:
        key = generate_key(password)

        with open(input_file, "rb") as file:
            data = file.read()

        iv = data[:16]
        ciphertext = data[16:]

        cipher = AES.new(key, AES.MODE_CBC, iv)

        plaintext = unpad(
            cipher.decrypt(ciphertext),
            AES.block_size
        )

        with open(output_file, "wb") as file:
            file.write(plaintext)

        print("\n[✓] File berhasil didekripsi")
        print(f"Output : {output_file}")

    except ValueError:
        print("\n[!] Password salah atau file rusak")

    except Exception as e:
        print(f"\n[!] Error: {e}")


# Menu utama
def main():

    while True:

        print("\n==============================")
        print(" AES FILE ENCRYPTION")
        print("==============================")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("\nPilih menu: ")

        if choice == "1":

            input_file = input("Nama file yang akan dienkripsi: ")

            if not os.path.exists(input_file):
                print("\n[!] File tidak ditemukan")
                continue

            output_file = input(
                "Nama file hasil enkripsi: "
            )

            password = getpass("Masukkan password: ")

            encrypt_file(
                input_file,
                output_file,
                password
            )

        elif choice == "2":

            input_file = input(
                "Nama file terenkripsi: "
            )

            if not os.path.exists(input_file):
                print("\n[!] File tidak ditemukan")
                continue

            output_file = input(
                "Nama file hasil dekripsi: "
            )

            password = getpass("Masukkan password: ")

            decrypt_file(
                input_file,
                output_file,
                password
            )

        elif choice == "3":
            print("\nProgram selesai.")
            break

        else:
            print("\n[!] Pilihan tidak valid")


if __name__ == "__main__":
    main() 