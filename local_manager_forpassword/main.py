import secrets
import string
import cryptography

def create_password():
    alf = string.ascii_letters + string.digits + "!#$^*"
    password = ''
    for i in range(16):
        password += (secrets.choice(alf))

    return password

print(create_password())