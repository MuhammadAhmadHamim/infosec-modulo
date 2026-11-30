"""
ROT13 Cipher
============

A Caesar cipher with the shift fixed at 13. Because the alphabet has
26 letters, shifting by 13 twice returns every letter to where it
started, so applying the cipher a second time decrypts it.

Terminology
-----------
Plaintext   the original, readable message
Cipher      the encrypted message (ciphertext)

How it works
------------
Each letter is converted to its index (A=0 ... Z=25), shifted by 13,
and wrapped around with mod 26, with non-letters being unchanged:

    Encryption:  E(x) = (x + 13) mod 26
    Decryption:  D(y) = (y - 13) mod 26

Example:
    HELLO  ->  URYYB   (and back again with decryption)

Self-inverse
------------
Since 13 + 13 = 26 = 0 (mod 26), encrypting is the same operation as
decrypting: E(E(x)) = x. The two functions are kept separate here so
the direction of each step stays explicit, but they could be one.

Key
---
There is no secret. The shift is always 13, so anyone who recognises
the cipher can undo it. ROT13 is used to hide spoilers or punchlines
from a casual glance, never to protect anything.

Functions
---------
encrypt(m, key)   returns the cipher for the uppercase message m
decrypt(c, key)   returns the original message for the cipher c
                  (key is the plain alphabet, not a secret)

Limitations
-----------
It is Caesar with exactly one possible key, so there is nothing to
search or guess. It also keeps letter frequencies and word shapes.
Only letters A-Z are supported. For learning only; it offers no real
security.
"""
key = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def encrypt(m, key):
    cipher = ''

    for ch in m:
        if ch not in key: 
            cipher += ch; 
            continue

        index = key.index(ch)
        index = (index + 13) % 26
        cipher = cipher + key[index]
    
    return cipher

def decrypt(c, key):
    message = ''

    for ch in c:
        if ch not in key: 
            message += ch;
            continue

        index = key.index(ch)
        index = (index - 13) % 26
        message = message + key[index]
    
    return message

message = input('Enter your message:').upper()

cipherText = encrypt(message, key)
originalMessage = decrypt(cipherText, key)

print('Cipher:', cipherText)
print('Original Message:', originalMessage)