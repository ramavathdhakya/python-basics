alphabets = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
             "v", "w", "x", "y", "z"]

def caesar_cipher(direction, text, shift):
    message = ""
    shift = shift % 26
    for l in text:
        if l in alphabets:
            s = alphabets.index(l)
            if direction == "decrypt" or direction == "decryption":
                new_shift = (s - shift) % 26   # subtract shift
            else:
                new_shift = (s + shift) % 26   # add shift
            new_letter = alphabets[new_shift]
            message += new_letter
        else:
            message += l
    print(f"Your {direction}ed message: {message}")

option = input("What would you like to do? encrypt/decrypt: ")
s = int(input("How many shifts would you like? "))
t = input("What is your message?: ")

caesar_cipher(option, t, s)
