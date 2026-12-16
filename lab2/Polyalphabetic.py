def encrypt(plaintext, key):
    ciphertext = ""

    key = key.upper()
    plaintext = plaintext.upper()

    for i in range(len(plaintext)):
        p = ord(plaintext[i]) - ord('A')
        k = ord(key[i % len(key)]) - ord('A')

        c = (p + k) % 26

        ciphertext += chr(c + ord('A'))

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""

    key = key.upper()
    ciphertext = ciphertext.upper()

    for i in range(len(ciphertext)):
        c = ord(ciphertext[i]) - ord('A')
        k = ord(key[i % len(key)]) - ord('A')

        p = (c - k) % 26

        plaintext += chr(p + ord('A'))

    return plaintext


# Main Program
plaintext = input("Enter plaintext: ")
key = input("Enter key: ")

encrypted = encrypt(plaintext, key)
print("Ciphertext:", encrypted)

decrypted = decrypt(encrypted, key)
print("Decrypted text:", decrypted)
