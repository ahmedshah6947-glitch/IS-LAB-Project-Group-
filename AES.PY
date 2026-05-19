from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# ---------------- AES Helper Functions ----------------
def pad(data):
    padding_len = 16 - (len(data) % 16)
    return data + chr(padding_len) * padding_len


def unpad(data):
    padding_len = ord(data[-1])
    return data[:-padding_len]


# ---------------- AES Encrypt ----------------
def encrypt_data(plain_text, key):
    plain_text = pad(plain_text)
    iv = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(plain_text.encode())

    return base64.b64encode(iv + ciphertext).decode()


# ---------------- AES Decrypt ----------------
def decrypt_data(cipher_text, key):
    cipher_data = base64.b64decode(cipher_text)

    iv = cipher_data[:16]
    ciphertext = cipher_data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext).decode()

    return unpad(decrypted)


# ---------------- Banking System Example ----------------
class BankingSystem:
    def __init__(self):
        self.key = get_random_bytes(32)  # AES-256 Key
        self.accounts = {}

    def create_account(self, name, balance):
        details = f"Name:{name},Balance:{balance}"
        encrypted_details = encrypt_data(details, self.key)
        self.accounts[name] = encrypted_details
        print("Account Created Successfully (Encrypted Stored).")

    def view_account(self, name):
        if name in self.accounts:
            decrypted_details = decrypt_data(self.accounts[name], self.key)
            print("Decrypted Account Details:", decrypted_details)
        else:
            print("Account Not Found!")

    def deposit(self, name, amount):
        if name in self.accounts:
            decrypted_details = decrypt_data(self.accounts[name], self.key)

            parts = decrypted_details.split(",")
            balance = int(parts[1].split(":")[1])

            balance += amount
            updated_details = f"Name:{name},Balance:{balance}"

            self.accounts[name] = encrypt_data(updated_details, self.key)
            print("Deposit Successful!")
        else:
            print("Account Not Found!")

    def withdraw(self, name, amount):
        if name in self.accounts:
            decrypted_details = decrypt_data(self.accounts[name], self.key)

            parts = decrypted_details.split(",")
            balance = int(parts[1].split(":")[1])

            if balance >= amount:
                balance -= amount
                updated_details = f"Name:{name},Balance:{balance}"

                self.accounts[name] = encrypt_data(updated_details, self.key)
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")
        else:
            print("Account Not Found!")


# ---------------- Main Program ----------------
if __name__ == "__main__":
    bank = BankingSystem()

    bank.create_account("Ali", 5000)
    bank.view_account("Ali")

    bank.deposit("Ali", 2000)
    bank.view_account("Ali")

    bank.withdraw("Ali", 1000)
    bank.view_account("Ali")