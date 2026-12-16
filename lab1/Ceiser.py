
def encrypt(text, key):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + key) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + key) % 26 + 97)

        else:
            result += char

    return result


def decrypt(text, key):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 - key) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 - key) % 26 + 97)

        else:
            result += char

    return result


# Main program
while True:
    print("\n--- CAESAR CIPHER ---")
    print("1. Encryption")
    print("2. Decryption")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        text = input("Enter plaintext: ")
        key = int(input("Enter shift key: "))

        print("Encrypted text:", encrypt(text, key))

    elif choice == '2':
        text = input("Enter ciphertext: ")
        key = int(input("Enter shift key: "))

        print("Decrypted text:", decrypt(text, key))

    elif choice == '3':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
