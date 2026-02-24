import random
from ciphers.caesar import encrypt as caesar_encrypt
from ciphers.affine import encrypt as affine_encrypt
from ciphers.vigenere import encrypt as vigenere_encrypt
def run_pipeline(plaintext, caesar_shift, affine_a, affine_b, vigenere_key, order=None):
    """
    Runs the meta-cipher pipeline (Caesar, Affine, Vigenere) in either:
    - Random order (default), OR
    - User-defined order (if `order` is provided)
    Args:
        plaintext (str): message to encrypt
        caesar_shift (int): shift for caesar
        affine_a (int): 'a' key for affine
        affine_b (int): 'b' key for affine
        vigenere_key (str): keyword for vigenere
        order (list[str] | None): e.g. ["Vigenere", "Caesar", "Affine"]
    Returns:
        steps (list[tuple[str, str]]): list of (cipher_name, intermediate_text)
    """
    steps = []
    text = plaintext
    # Define available ciphers (name -> function)
    cipher_map = {
        "Caesar": lambda t: caesar_encrypt(t, caesar_shift),
        "Affine": lambda t: affine_encrypt(t, affine_a, affine_b),
        "Vigenere": lambda t: vigenere_encrypt(t, vigenere_key),
    }
    # Default cipher order list
    cipher_names = ["Caesar", "Affine", "Vigenere"]
    # If user defined an order, validate & use it; else randomize
    if order is not None:
        # Basic validation: must be exactly these 3, no duplicates
        if (
            isinstance(order, list)
            and len(order) == 3
            and set(order) == set(cipher_names)
        ):
            cipher_names = order
        else:
            # If invalid user order, fall back to random (safe behavior)
            random.shuffle(cipher_names)
    else:
        random.shuffle(cipher_names)
    # Apply ciphers in the chosen order
    for name in cipher_names:
        text = cipher_map[name](text)
        steps.append((name, text))
    return steps