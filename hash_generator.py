import bcrypt

# Choose a password for your first manager
password = "adminpass"

# Generate the hash
hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

print("Copy this entire line into your SQL statement:")
print(hashed_password.decode('utf-8'))

# $2b$12$tcwIk5jHqw3LvFNlrYPw6u13qdhcmdT1ksUnubOpUK8yqt2uqCaYO