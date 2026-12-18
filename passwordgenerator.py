import random
import string

# Characters used for password generation
letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

all_characters = letters + numbers + symbols

# Get password length from user
length = int(input("Enter password length: "))

# Generate password
password = ""

for i in range(length):
    password += random.choice(all_characters)

print("Your generated password is:", password)
