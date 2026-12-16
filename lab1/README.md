# Caesar Cipher -- Cyber Security Lab Report

## 1. Experiment Title

**Implementation of Caesar Cipher for Encryption and Decryption Using
Python**

## 2. Objectives

The objectives of this experiment are:

1.  To understand the basic concepts of classical cryptography.
2.  To study the working principle of the Caesar Cipher.
3.  To implement encryption and decryption using Python.
4.  To understand the role of a secret key in cryptography.
5.  To develop a menu-driven Python program for encryption and
    decryption.

## 3. Introduction

Cryptography is the technique of securing information by converting
readable data into an unreadable format to prevent unauthorized access.
It plays an important role in maintaining the confidentiality and
security of information during communication.

Caesar Cipher is one of the simplest and oldest encryption techniques.
It is a type of substitution cipher in which each letter in the
plaintext is replaced by another letter at a fixed number of positions
down the alphabet.

It is named after Julius Caesar, who is traditionally associated with
using this technique to communicate securely.

In Caesar Cipher, a numerical key determines how many positions each
character is shifted. The same key is used for both encryption and
decryption.

## 4. Theory

Caesar Cipher is a monoalphabetic substitution cipher. It replaces each
alphabetic character with another character based on a fixed shift
value.

For example, if the key is 3:

  Plaintext    A   B   C   D   E
  ------------ --- --- --- --- ---
  Ciphertext   D   E   F   G   H

Each character is shifted three positions forward.

### Encryption Formula

\[ C = (P + K) `\bmod 26`{=tex} \]

### Decryption Formula

\[ P = (C - K) `\bmod 26`{=tex} \]

Where:

-   **P** = Position of the plaintext character.
-   **C** = Position of the ciphertext character.
-   **K** = Secret key (shift value).
-   **26** = Total number of letters in the English alphabet.

The modulo operation ensures that shifting continues from the beginning
of the alphabet after reaching Z.

## 5. Working Principle

Caesar Cipher works in two main stages.

### A. Encryption

1.  Take the plaintext as input.
2.  Take the shift key from the user.
3.  Convert each alphabetic character into its corresponding numerical
    position.
4.  Shift the position forward according to the key.
5.  Apply modulo 26 to keep the result within the alphabet range.
6.  Convert the resulting position back into a character.
7.  Display the encrypted message (ciphertext).

### B. Decryption

1.  Take the ciphertext as input.
2.  Take the same shift key used during encryption.
3.  Convert each character into its numerical position.
4.  Shift the position backward according to the key.
5.  Apply modulo 26.
6.  Convert the resulting position back into a character.
7.  Display the original message (plaintext).

## 6. Algorithm

1.  Start the program.
2.  Display the menu:
    -   1.  Encryption
    -   2.  Decryption
    -   3.  Exit
3.  Read the user's choice.
4.  If the choice is 1:
    -   Read plaintext.
    -   Read the shift key.
    -   Apply the encryption formula.
    -   Display ciphertext.
5.  If the choice is 2:
    -   Read ciphertext.
    -   Read the shift key.
    -   Apply the decryption formula.
    -   Display plaintext.
6.  If the choice is 3, terminate the program.
7.  Otherwise, display an invalid choice message.
8.  Repeat the process until the user selects Exit.
9.  Stop.

## 7. Python Source Code

``` python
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


# Main Program
while True:
    print("\\n--- CAESAR CIPHER ---")
    print("1. Encryption")
    print("2. Decryption")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        text = input("Enter plaintext: ")
        key = int(input("Enter shift key: "))

        encrypted = encrypt(text, key)
        print("Encrypted text:", encrypted)

    elif choice == '2':
        text = input("Enter ciphertext: ")
        key = int(input("Enter shift key: "))

        decrypted = decrypt(text, key)
        print("Decrypted text:", decrypted)

    elif choice == '3':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
```

## 8. Sample Input and Output

### Test Case 1: Encryption

``` text
--- CAESAR CIPHER ---
1. Encryption
2. Decryption
3. Exit

Enter your choice: 1
Enter plaintext: HELLO
Enter shift key: 3
Encrypted text: KHOOR
```

### Test Case 2: Decryption

``` text
--- CAESAR CIPHER ---
1. Encryption
2. Decryption
3. Exit

Enter your choice: 2
Enter ciphertext: KHOOR
Enter shift key: 3
Decrypted text: HELLO
```

### Test Case 3: Exit

``` text
Enter your choice: 3
Exiting program...
```

## 9. Observation Table

    S.N. Plaintext     Key Ciphertext
  ------ ----------- ----- ------------
       1 HELLO           3 KHOOR
       2 ABCD            2 CDEF
       3 WORLD           5 BTWQI
       4 PYTHON          4 TCXLSR
       5 ATTACK          3 DWWDFN

## 10. Advantages

1.  Simple and easy to understand.
2.  Easy to implement using programming languages.
3.  Requires very little computational power.
4.  Demonstrates the basic concepts of encryption and decryption.
5.  Useful for learning classical cryptography.

## 11. Disadvantages

1.  It provides very weak security.
2.  It has only 25 possible non-zero shift keys.
3.  It can easily be broken using brute-force attacks.
4.  It is vulnerable to frequency analysis.
5.  It is not suitable for modern secure communication.

## 12. Applications

1.  Educational purposes for understanding cryptography.
2.  Learning basic encryption and decryption techniques.
3.  Understanding substitution ciphers.
4.  Demonstrating the use of secret keys in communication.

## 13. Result

The Caesar Cipher was successfully implemented using Python. The program
successfully performed both encryption and decryption based on the shift
key provided by the user. The menu-driven program also allowed users to
select different operations and exit the program.

## 14. Conclusion

From this experiment, we learned about the working principle of Caesar
Cipher, which is one of the simplest classical encryption techniques. We
successfully implemented encryption and decryption using Python
programming.

We also understood how a secret key is used to shift alphabetic
characters and how mathematical modulo operations help maintain the
correct alphabet range.

Thus, the experiment helped us understand the fundamental concepts of
cryptography and the importance of encryption in information security.

