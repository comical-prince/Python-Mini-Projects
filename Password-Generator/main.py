import secrets
import string

def password_generator(length):
    character = string.ascii_letters + string.digits + string.punctuation

    password = [secrets.choice(character) for _ in range(length)]
    password = "".join(password)

    return password



length = int(input("Enter the length of Password : "))
if length <= 0 :
    print("Enter a valid integer.")
else :
    print(password_generator(length))