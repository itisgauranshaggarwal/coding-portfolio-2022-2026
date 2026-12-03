def encrypt(text, mapping):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            # Use the predefined mapping for each letter
            encrypted_text += mapping.get(char.lower(), char) + ' '  # Add a space after each encrypted letter
        else:
            encrypted_text += char  # Keep non-alphabetic characters unchanged
    return encrypted_text.strip()  # Remove trailing space

def decrypt(encrypted_text, mapping):
    reverse_mapping = {value.strip(): key for key, value in mapping.items()}  # Strip spaces from the mapping
    decrypted_text = ""
    for word in encrypted_text.split():
        decrypted_text += reverse_mapping.get(word, word)
    return decrypted_text

# Mapping for each letter
mapping = {
    'a': '01000001',
    'b': '01000010',
    'c': '01000011',
    'd': '01000100',
    'e': '01000101',
    'f': '01000110',
    'g': '01000111',
    'h': '01001000',
    'i': '01001001',
    'j': '01001010',
    'k': '01001011',
    'l': '01001100',
    'm': '01001101',
    'n': '01001110',
    'o': '01001111',
    'p': '01010000',
    'q': '01010001',
    'r': '01010010',
    's': '01010011',
    't': '01010100',
    'u': '01010101',
    'v': '01010110',
    'w': '01010111',
    'x': '01011000',
    'y': '01011001',
    'z': '01011010'
}

while True:
    choice = input("Encrypt or Decrypt (E/D): ")
    if choice.lower() == 'e':
        text_to_encrypt = input('Enter text to encrypt: ')
        encrypted_result = encrypt(text_to_encrypt, mapping)
        print("Encrypted:", encrypted_result)
    elif choice.lower() == 'd':
        text_to_decrypt = input('Enter text to decrypt: ')
        decrypted_result = decrypt(text_to_decrypt, mapping)
        print("Decrypted:", decrypted_result)
    else:
        print("Invalid choice. Please enter 'E' for encryption or 'D' for decryption.")
