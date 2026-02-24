def encrypt(text, key):
    result = ""
    key = key.upper()
    k = 0
    for ch in text.upper():
        if ch.isalpha():
            result += chr((ord(ch) - 65 + ord(key[k % len(key)]) - 65) % 26 + 65)
            k += 1
        else:
            result += ch
    return result
