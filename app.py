import math
import streamlit as st
from core.pipeline import run_pipeline
from core.entropy import calculate_entropy

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Meta-Cipher Generator",
    page_icon="🔐",
    layout="wide"
)

# ---------------- Header ----------------
st.markdown(
    """
    <h1 style='text-align: center;'>🔐 Randomized Meta-Cipher Generator</h1>
    <h4 style='text-align: center;'>Caesar • Affine • Vigenère</h4>
    <hr>
    """,
    unsafe_allow_html=True
)

# ---------------- Sidebar ----------------
st.sidebar.title("⚙️ Project Controls")
st.sidebar.markdown("**Cipher Configuration**")
st.sidebar.info(
    """
    - Caesar (Shift = 3)
    - Affine (a = 5, b = 8)
    - Vigenère (Key = KEY)
    """
)

st.sidebar.markdown("---")
st.sidebar.markdown("📘 **About Project**")
st.sidebar.write(
    "This application demonstrates a **meta-cipher** by combining "
    "multiple classical ciphers in a **random or user-defined order** and evaluating "
    "security using **Shannon Entropy**."
)

# ---------------- Ordering Mode ----------------
st.sidebar.markdown("---")
st.sidebar.markdown("## 🔀 Cipher Ordering Mode")

mode = st.sidebar.radio(
    "Select ordering rule",
    ["Random", "User-defined"],
    index=0
)

cipher_options = ["Caesar", "Affine", "Vigenere"]
user_order = None

if mode == "User-defined":
    st.sidebar.markdown("### ✅ Choose Cipher Order")
    st.sidebar.caption("Select all 3 ciphers in the exact order you want.")

    user_order = st.sidebar.multiselect(
        "Order (must select all 3)",
        cipher_options,
        default=["Caesar", "Affine", "Vigenere"]
    )

# ---------------- Cipher Parameters ----------------
st.sidebar.markdown("---")
st.sidebar.markdown("## 🔑 Cipher Parameters")

caesar_shift = st.sidebar.number_input(
    "Caesar Shift",
    min_value=1,
    max_value=25,
    value=3
)

affine_a = st.sidebar.number_input(
    "Affine 'a' (coprime with 26)",
    min_value=1,
    max_value=25,
    value=5
)

affine_b = st.sidebar.number_input(
    "Affine 'b'",
    min_value=0,
    max_value=25,
    value=8
)

vigenere_key = st.sidebar.text_input(
    "Vigenère Key",
    value="KEY"
)

# ---------------- Main Input ----------------
st.markdown("## ✍️ Plaintext Input")
plaintext = st.text_area(
    "Enter the message to encrypt",
    height=150,
    placeholder="Example: HELLO WORLD"
)

encrypt_btn = st.button("🔒 Encrypt Message")

# ---------------- Encryption Logic ----------------
if encrypt_btn:
    if plaintext.strip() == "":
        st.warning("⚠️ Please enter plaintext before encryption.")
        st.stop()

    # Validate Affine key
    if math.gcd(affine_a, 26) != 1:
        st.error("Affine 'a' must be coprime with 26")
        st.stop()

    # Validate user-defined order
    if mode == "User-defined":
        if not user_order or len(user_order) != 3:
            st.error("Please select exactly 3 ciphers in the desired order.")
            st.stop()
        if set(user_order) != set(cipher_options):
            st.error("Order must include Caesar, Affine, and Vigenere exactly once.")
            st.stop()

    # Run pipeline
    steps = run_pipeline(
        plaintext,
        caesar_shift,
        affine_a,
        affine_b,
        vigenere_key,
        order=user_order if mode == "User-defined" else None
    )

    # Display which ordering was used
    st.markdown("### 🧭 Ordering Used")
    st.write(f"**Mode:** {mode}")
    st.write("**Order:** " + " → ".join([name for name, _ in steps]))

    col1, col2 = st.columns(2)

    # ---------- Left Column ----------
    with col1:
        st.markdown("### 🔄 Cipher Pipeline")
        for i, (name, _) in enumerate(steps, start=1):
            st.success(f"Step {i}: {name} Cipher")

        st.markdown("### 📊 Entropy Meaning")
        st.info(
            "Higher entropy indicates more randomness, "
            "making the ciphertext harder to analyze."
        )

    # ---------- Right Column ----------
    with col2:
        st.markdown("### 📜 Intermediate Ciphertexts")
        for name, text in steps:
            with st.expander(f"{name} Output"):
                st.code(text)

    # ---------- Final Output ----------
    final_text = steps[-1][1]
    entropy = calculate_entropy(final_text)

    st.markdown("---")
    st.markdown("## 🔐 Final Ciphertext")
    st.code(final_text)

    st.markdown("## 📈 Entropy Result")
    st.metric(label="Shannon Entropy", value=round(entropy, 4))

    # ---------- Strength Label ----------
    if entropy < 3:
        st.error("🔴 Strength: Low")
    elif entropy < 4:
        st.warning("🟡 Strength: Medium")
    else:
        st.success("🟢 Strength: High")
