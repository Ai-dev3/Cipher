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

Open a terminal in the project folder and start Python:

```bash
python
```

Then import and use the functions:

```python
from cipher import Shift, Rotate, Duplicate, unduplicate, Swap

print(Shift("HORSE", "H", 0, 1))     # IORSE
print(Rotate("R", 1, "HORSE"))       # EHORS
print(Duplicate("HORSE", 0, 2))      # HHHORSE
print(unduplicate("HHHORSE", 0, 2))  # HORSE
print(Swap("HORSE", 0, 4))           # EORSH
```

To reverse a sequence, apply the inverse operations manually in reverse order.

## Author

**Aiden Zhu**


