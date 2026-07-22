import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter the password length: "))

# Characters to use in password
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password)