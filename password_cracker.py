import hashlib

def crack_sha1_hash(hash, use_salts=False):

    with open("top-10000-passwords.txt", "r") as file:
        passwords = file.readlines()

    salts = []
    if use_salts:
        with open("known-salts.txt", "r") as file:
            salts = [line.strip() for line in file.readlines()]

    for password in passwords:
        password = password.strip()
        if use_salts:
            for salt in salts:
                for salted in (password + salt, salt + password):
                    if hashlib.sha1(salted.encode()).hexdigest() == hash:
                        return password
        else:
            if hashlib.sha1(password.encode()).hexdigest() == hash:
                return password
    return "PASSWORD NOT IN DATABASE"

print(crack_sha1_hash("b305921a3723cd5d70a375cd21a61e60aabb84ec", False))
print(crack_sha1_hash("c7ab388a5ebefbf4d550652f1eb4d833e5316e3e", False))
print(crack_sha1_hash("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8", False))

print(crack_sha1_hash("53d8b3dc9d39f0184144674e310185e41a87ffd5", True))
print(crack_sha1_hash("da5a4e8cf89539e66097acd2f8af128acae2f8ae", True))
print(crack_sha1_hash("ea3f62d498e3b98557f9f9cd0d905028b3b019e1", True))