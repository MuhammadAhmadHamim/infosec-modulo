"""
Atbash Cipher
=============

A substitution cipher that reverses the alphabet: A becomes Z, B becomes
Y, C becomes X, and so on. The name comes from the Hebrew alphabet,
where the same idea was used (aleph-tav-beth-shin).

Terminology
-----------
Plaintext   the original, readable message
Cipher      the encrypted message (ciphertext)

How it works
------------
Each letter is converted to its index (A=0 ... Z=25) and mirrored
around the middle of the alphabet:

    Encryption:  E(x) = 25 - x
    Decryption:  D(y) = 25 - y

    plain  : ABCDEFGHIJKLMNOPQRSTUVWXYZ
    cipher : ZYXWVUTSRQPONMLKJIHGFEDCBA

Example:
    HELLO  ->  SVOOL   (and back again with decryption)

Relation to other ciphers
-------------------------
Atbash is the Affine cipher with a = 25 (that is, -1) and b = 25:
E(x) = (25x + 25) mod 26 = (25 - x) mod 26. It is also a single fixed
monoalphabetic substitution, the one where the cipher alphabet is the
plain alphabet reversed.

Self-inverse
------------
Mirroring twice puts every letter back: 25 - (25 - x) = x. Encryption
and decryption are therefore the same operation.

Key
---
There is no secret. The mapping is always the reversed alphabet.

Functions
---------
encrypt(m)   returns the cipher for the uppercase message m
decrypt(c)   returns the original message for the cipher c

Limitations
-----------
With a single fixed mapping and no key, anyone who knows the cipher can
decrypt it, and letter frequencies survive encryption. Spaces are
dropped during encryption, so decryption returns the message without
them. Only letters A-Z are supported. For learning only; it offers no
real security.
"""
def encrypt(m):
    cipher = ''

    for ch in m:
        if ch.isalpha():
            originalIndex = ord(ch) - 65
            index = (ord('Z') - 65) - originalIndex
            cipher += chr(index + 65)
        else:
            continue

    return cipher

def decrypt(cipher):
    result = ''

    for ch in cipher:
            index = ord(ch) - 65
            originalIndex = (ord('Z') - 65) - index
            result += chr(originalIndex + 65)

    return result

m = input('Enter your message:')
m = m.upper()

cipherText = encrypt(m)
print('Cipher:', cipherText)

originalMessage = decrypt(cipherText)
print('Original Message:', originalMessage)