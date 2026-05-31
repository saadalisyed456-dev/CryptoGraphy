from cryptography.fernet import Fernet

message = "Follow me"
print(f"Orignal: {message}")

key = Fernet.generate_key()
fernet = Fernet(key)

encrypted = fernet.encrypt(
    message.encode())
print(f"{encrypted=}")

decrypted = fernet.decrypt( 
  encrypted).decode()
print(f"{decrypted=}")