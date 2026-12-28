# Basic Encryption & Decryption

**DecodeLabs | Cyber Security Internship | Project 2**  
**Developer:** Urwa Zainab  
**Programming Language:** Python 3  
**Technique:** Caesar Cipher

---

## 1. Project Overview

Basic Encryption & Decryption is a Python application that demonstrates how plain text can be converted into encrypted text and then converted back into its original form.

The project uses the Caesar Cipher, a basic substitution technique in which alphabetic characters are shifted by a fixed number of positions using a shift key. The application provides a menu to encrypt messages, decrypt messages, or exit.

## 2. Project Objectives

- Understand basic encryption and decryption concepts.
- Implement the Caesar Cipher algorithm using Python.
- Convert plaintext into ciphertext.
- Recover the original message through decryption.
- Understand how a shift key works.
- Practise Python functions, loops, and conditional statements.

## 3. Features

- Interactive menu-driven interface.
- Message encryption using Caesar Cipher.
- Message decryption using the same shift key.
- User-defined shift key from 1 to 25.
- Preserves uppercase and lowercase letters.
- Preserves spaces, numbers, and punctuation.
- Displays the encrypted or decrypted result.
- Handles invalid shift-key input.
- Allows multiple operations in one session.

## 4. Technologies Used

- Python 3
- Visual Studio Code
- Python standard library

No external libraries are required.

## 5. Understanding Caesar Cipher

Caesar Cipher is a substitution technique in which each alphabetic character is shifted by a fixed number of positions.

For example, with a shift key of 3:

| Original | Encrypted |
|---|---|
| A | D |
| B | E |
| C | F |
| H | K |
| E | H |
| L | O |
| O | R |

The word `HELLO` becomes `KHOOR`.

### Encryption Formula

`E(x) = (x + n) % 26`

### Decryption Formula

`D(x) = (x - n) % 26`

Where:
- `x` is the character's position in the alphabet.
- `n` is the shift key.
- `% 26` keeps the result within the 26-letter alphabet.

## 6. How the Application Works

1. **Input:** The user enters a message and a shift key.
2. **Process:** The Caesar Cipher algorithm shifts alphabetic characters according to the selected key.
3. **Output:** The application displays the encrypted or decrypted message.

**Encryption:** Plaintext → Shift Algorithm → Ciphertext

**Decryption:** Ciphertext → Reverse Shift → Original Plaintext

## 7. Python Concepts Used

| Function / Concept | Purpose |
|---|---|
| `ord()` | Converts a character into its Unicode numeric value. |
| `chr()` | Converts a numeric value into a character. |
| `%` | Performs modulo arithmetic to wrap around the alphabet. |
| `for` loop | Processes each character in the message. |
| `if / elif / else` | Handles different character conditions. |
| Functions | Organize encryption and decryption operations. |
| `while` loop | Keeps the main menu running. |
| `try / except` | Handles invalid numerical input. |

## 8. How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in Visual Studio Code or a terminal.
4. Run:

```bash
python encryption_decryption.py
```

If your system uses `python3`, run:

```bash
python3 encryption_decryption.py
```

5. Select an option from the main menu.
6. Enter your message and shift key.
7. View the result.

## 9. Example Output

### Encryption Example

**Input:**

```text
Enter your message: HELLO
Enter shift key (1-25): 3
```

**Output:**

```text
ENCRYPTION SUCCESSFUL

Original Message : HELLO
Encrypted Message: KHOOR
Shift Key        : 3
```

### Decryption Example

**Input:**

```text
Enter encrypted message: KHOOR
Enter shift key (1-25): 3
```

**Output:**

```text
DECRYPTION SUCCESSFUL

Encrypted Message : KHOOR
Decrypted Message : HELLO
Shift Key         : 3
```

## 10. Security Limitations

Caesar Cipher is a basic educational encryption technique. It is not suitable for protecting real confidential information because:

- It has a very small key space.
- It can be broken by trying all possible shifts.
- It preserves patterns in the original text.
- It does not provide modern cryptographic security.

Modern applications use stronger, well-reviewed encryption algorithms such as AES.

## 11. Project Structure

```text
Basic-Encryption-Decryption/
├── encryption_decryption.py
└── README.md
```

## 12. Conclusion

This project demonstrates the fundamental concepts of encryption and decryption through the Caesar Cipher algorithm. It provides practical experience with character conversion, modular arithmetic, functions, loops, and conditional logic.

The project builds a foundation for understanding cryptography and the importance of data confidentiality in cybersecurity.

---

**Developed by:** Urwa Zainab  
**Organization:** DecodeLabs  
**Internship Project:** Cyber Security – Project 2
