def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    if not encrypt:
        shift = -shift

    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )

    return text.translate(translation_table)


def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    return caesar(text, shift, False)



user_text = input("Enter your message: ")

try:
    user_shift = int(input("Enter shift value (1–25): "))
except ValueError:
    print("Shift must be a number.")
    exit()

choice = input("Type 'e' to encrypt or 'd' to decrypt: ").lower()

if choice == 'e':
    result = encrypt(user_text, user_shift)
elif choice == 'd':
    result = decrypt(user_text, user_shift)
else:
    result = "Invalid choice."

print("Result:", result)