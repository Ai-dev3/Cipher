# Cipher
Python program for encrypting and decrypting messages using shift, rotate, duplicate, and trade transformations.

## Features

The program supports four transformation operations:

* **Shift (`S`)** — Shifts a character forward or backward through the alphabet.
* **Rotate (`R`)** — Rotates the entire message left or right.
* **Duplicate (`D`)** — Creates copies of a character at a specified index.
* **Trade (`T`)** — Swaps the characters at two specified indices.

The program also supports reversing transformations to decrypt an encrypted message.

## Transformation Format

All character indices are **0-based**.

| Operation | Format   | Description                                    |
| --------- | -------- | ---------------------------------------------- |
| Shift     | `Sa[,n]` | Shifts character at index `a` by `n` positions |
| Rotate    | `R[n]`   | Rotates the message `n` positions              |
| Duplicate | `Da[,n]` | Adds `n` copies of the character at index `a`  |
| Trade     | `Ta,b`   | Swaps the characters at indices `a` and `b`    |

Negative values can be used for shifts and rotations.

## Example

Given the message:

```text
HORSE
```

A transformation such as:

```text
T2,4;S4;R
```

applies the operations in order:

1. Swap characters at indices 2 and 4
2. Shift the character at index 4
3. Rotate the resulting message

For decryption, the transformations are reversed in order and each operation is undone.

## Running the Program

Run the Python file:

```text
python ciphers.py
```

Choose either:

```text
E
```

to encrypt a message or:

```text
D
```

to decrypt a message.

Then enter the message and the transformation operations when prompted.

## Author

**Aiden Zhu**


