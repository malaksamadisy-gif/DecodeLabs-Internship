text= input("Enter the text:")
key=int(input("Enter the key:"))
encrypted=""

for i in text:
    
    if i.isalpha():
        shift = key % 26
        if i.islower():
            encrypted += chr((ord(i) - ord('a') + shift) % 26 + ord('a'))
        else:
            encrypted += chr((ord(i) - ord('A') + shift) % 26 + ord('A'))
    else:
        encrypted += i

print("Encrypted text:", encrypted)
decrypted=""

for i in encrypted:
    if i.isalpha():
        shift = key % 26
        if i.islower():
            decrypted += chr((ord(i) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted += chr((ord(i) - ord('A') - shift) % 26 + ord('A'))
    else:
        decrypted += i

print("Decrypted text:", decrypted)
