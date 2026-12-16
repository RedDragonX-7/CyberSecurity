# Lab Report: Polyalphabetic Cipher (Vigenère Cipher)

## 1. Objective

- To understand the working of substitution ciphers.
- To understand the difference between monoalphabetic and polyalphabetic ciphers.
- To implement the polyalphabetic (Vigenère) cipher in Python for encryption and decryption.
- To analyse its strengths and weaknesses.

## 2. Theory

### 2.1 Polyalphabetic Cipher

A polyalphabetic cipher is a substitution cipher that uses **more than one substitution alphabet**. Unlike the Caesar cipher, where every letter is shifted by the same amount, here the shift changes from letter to letter, so the same plaintext letter can produce different ciphertext letters.

The **Vigenère cipher** is the best-known example. It uses a keyword that is repeated along the length of the plaintext. Each key letter gives a shift value (A = 0, B = 1, ..., Z = 25).

### 2.2 Formulas

```
Encryption:  Ci = (Pi + Ki) mod 26
Decryption:  Pi = (Ci - Ki) mod 26
```

where
- `Pi` = i-th plaintext letter (0-25)
- `Ki` = i-th key letter (0-25), with the key repeated as needed
- `Ci` = i-th ciphertext letter (0-25)

### 2.3 Worked Example

Plaintext: `ATTACKATDAWN`  Key: `LEMON`

| Plaintext  | A | T | T | A | C | K | A | T | D | A | W | N |
|------------|---|---|---|---|---|---|---|---|---|---|---|---|
| Key (repeated) | L | E | M | O | N | L | E | M | O | N | L | E |
| Ciphertext | L | X | F | O | P | V | E | F | R | N | H | R |

Ciphertext: `LXFOPVEFRNHR`

Notice that the plaintext `A` becomes `L`, `O`, `E` and `N` at different positions, and `T` becomes `X` and `F`. This hides letter frequencies.

## 3. Requirements

- Python 3.x
- No external libraries

## 4. Algorithm

**Encryption**
1. Read the plaintext and the key; convert both to uppercase.
2. For each plaintext letter at position `i`, take the key letter at position `i mod len(key)`.
3. Convert both letters to numbers 0-25 (`ord(ch) - ord('A')`).
4. Compute `c = (p + k) mod 26`.
5. Convert `c` back to a letter and append it to the ciphertext.

**Decryption**
1. Convert ciphertext and key to uppercase.
2. For each ciphertext letter, take the corresponding repeated key letter.
3. Compute `p = (c - k) mod 26`.
4. Convert `p` back to a letter and append it to the plaintext.

## 5. Source Code

```python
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
```

### Code Explanation

- `encrypt()` and `decrypt()` first convert the text and key to uppercase so that only the range A-Z needs to be handled.
- `ord(ch) - ord('A')` converts a letter to a number from 0 to 25; `chr(n + ord('A'))` converts it back.
- `key[i % len(key)]` repeats the key cyclically over the whole text.
- `% 26` wraps the result around the alphabet.
- The main program reads the plaintext and key, prints the ciphertext, then decrypts it again to verify that the original text is recovered.


## 7. Sample Output

**Test 1**
```
Enter plaintext: ATTACKATDAWN
Enter key: LEMON
Ciphertext: LXFOPVEFRNHR
Decrypted text: ATTACKATDAWN
```

**Test 2**
```
Enter plaintext: HELLO
Enter key: KEY
Ciphertext: RIJVS
Decrypted text: HELLO
```

## 8. Observations

- The same plaintext letter is encrypted to different ciphertext letters depending on its position (e.g. the two `L`s in `HELLO` become `J` and `V`).
- Decrypting with the same key returns the original plaintext, confirming that the implementation is correct.
- The output is always in uppercase because the program converts the input to uppercase.
- A longer key gives a larger key space and better security.

## 9. Comparison with Monoalphabetic (Caesar) Cipher

| Feature | Caesar (Monoalphabetic) | Vigenère (Polyalphabetic) |
|---|---|---|
| Key | One number (0-25) | A keyword |
| Alphabets used | 1 | Up to length of the key |
| Same letter -> same ciphertext? | Always | Not necessarily |
| Key space | 25 | 26^n for key length n |
| Frequency analysis | Easily broken | Much harder |
| Known attacks | Brute force, frequency analysis | Kasiski examination, index of coincidence |

## 10. Limitations

- The program works correctly only for **alphabetic input without spaces or symbols**. Spaces, digits and punctuation are not handled and would be converted into incorrect letters. The key must also contain letters only.
- Case is lost, because everything is converted to uppercase.
- Vigenère is still breakable: once the key length is found (Kasiski test), it reduces to several Caesar ciphers that can be solved by frequency analysis.
- A short or repeating key weakens the cipher.
- It is not secure for modern use; algorithms like AES should be used instead.

## 11. Conclusion

The polyalphabetic (Vigenère) cipher was implemented in Python and tested with sample inputs. Using a keyword to vary the shift for each letter hides letter-frequency patterns and is considerably stronger than a single-shift Caesar cipher. However, it can still be broken with classical cryptanalysis, so it is useful mainly for learning the principles that led to modern ciphers.
