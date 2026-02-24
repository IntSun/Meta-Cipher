def encrypt(text, a, b):
    result = ""
    for ch in text.upper():
        if ch.isalpha():
            result += chr((a * (ord(ch) - 65) + b) % 26 + 65)
        else:
            result += ch
    return result
