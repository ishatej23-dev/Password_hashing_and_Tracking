# Import the hashlib library for hashing functions
import hashlib
# Prompt user to enter a password
password=input("Enter the password:")
# Create a SHA-256 hash object and encode the password as bytes
hash_object=hashlib.sha256(password.encode())
# Get the hexadecimal representation of the hash
password_hash=hash_object.hexdigest()
# Display the resulting hash
print("The SHA-256 hash of the password is:",password_hash)
