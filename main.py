
from core.pipeline import run_pipeline
from core.entropy import calculate_entropy

plaintext = input("Enter Plaintext: ")
steps = run_pipeline(plaintext)

for name, text in steps:
    print(f"{name} Output: {text}")

final_text = steps[-1][1]
print("Final Entropy:", calculate_entropy(final_text))
