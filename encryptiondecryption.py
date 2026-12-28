# ==========================================
# BASIC ENCRYPTION & DECRYPTION
# DecodeLabs Internship - Project 2
# Developer: Urwa Zainab
# ==========================================

import string

# Terminal Colors
RESET = "\033[0m"
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"


# Header
def header():

    print("\n" + CYAN + "=" * 55)
    print("          CRYPTOGRAPHY SECURITY CONSOLE")
    print("                DecodeLabs | Task 2")
    print("=" * 55 + RESET)


# Caesar Cipher Encryption
def encrypt(text, shift):

    result = ""

    for char in text:

        if char.isupper():

            new_char = chr(
                (ord(char) - ord('A') + shift) % 26 + ord('A')
            )

            result += new_char

        elif char.islower():

            new_char = chr(
                (ord(char) - ord('a') + shift) % 26 + ord('a')
            )

            result += new_char

        else:

            result += char

    return result


# Caesar Cipher Decryption
def decrypt(text, shift):

    return encrypt(text, -shift)


# Encryption Menu
def encryption():

    print("\n" + BLUE + BOLD + "MESSAGE ENCRYPTION" + RESET)

    message = input("Enter your message: ")

    try:
        shift = int(input("Enter shift key (1-25): "))

        if not 1 <= shift <= 25:
            print(RED + "Shift key must be between 1 and 25." + RESET)
            return

    except ValueError:
        print(RED + "Please enter a valid number." + RESET)
        return

    encrypted = encrypt(message, shift)

    print("\n" + GREEN + "ENCRYPTION SUCCESSFUL" + RESET)

    print("Original Message :", message)
    print("Encrypted Message:", encrypted)
    print("Shift Key        :", shift)


# Decryption Menu
def decryption():

    print("\n" + BLUE + BOLD + "MESSAGE DECRYPTION" + RESET)

    message = input("Enter encrypted message: ")

    try:
        shift = int(input("Enter shift key (1-25): "))

        if not 1 <= shift <= 25:
            print(RED + "Shift key must be between 1 and 25." + RESET)
            return

    except ValueError:
        print(RED + "Please enter a valid number." + RESET)
        return

    decrypted = decrypt(message, shift)

    print("\n" + GREEN + "DECRYPTION SUCCESSFUL" + RESET)

    print("Encrypted Message :", message)
    print("Decrypted Message :", decrypted)
    print("Shift Key         :", shift)


# Main Program
def main():

    while True:

        header()

        print("\n" + BOLD + "MAIN MENU" + RESET)

        print("[1] Encrypt Message")
        print("[2] Decrypt Message")
        print("[3] Exit")

        print(CYAN + "-" * 55 + RESET)

        choice = input("Select an option (1-3): ")

        if choice == "1":

            encryption()

            input("\nPress Enter to return to menu...")

        elif choice == "2":

            decryption()

            input("\nPress Enter to return to menu...")

        elif choice == "3":

            print(GREEN + "\nThank you for using Cryptography Console!")
            print("Session ended. Goodbye, Urwa Zainab!" + RESET)

            break

        else:

            print(RED + "\nInvalid option! Try again." + RESET)

            input("\nPress Enter to continue...")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):

        print("\nProgram closed.")