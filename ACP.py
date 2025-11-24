import random
import string

def generate_strong_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    
    
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

 
    chars = string.ascii_letters + string.digits + string.punctuation
    password += [random.choice(chars) for _ in range(length - 4)]


    random.shuffle(password)

    return ''.join(password)

print("Generated Strong Password:", generate_strong_password(12))
