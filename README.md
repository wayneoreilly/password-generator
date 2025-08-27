# 🔑 Password Generator (Python)

A beginner-friendly yet **secure** command-line password generator written in Python.  
It uses the `secrets` module for cryptographically strong randomness and lets you control length, character sets, and whether to include ambiguous characters.

## ✨ Features
- Secure randomness via `secrets` (better than `random` for passwords)
- Customize length and character sets (lowercase, uppercase, digits, symbols)
- Excludes ambiguous characters by default (e.g., `O/0`, `l/1`, `|`)
- Generate multiple passwords at once

## 🚀 Quick Start
Requires **Python 3.8+**. No external packages.

```bash
# 1) Run with defaults (length=12)
python password_generator.py

# 2) Custom length
python password_generator.py -l 20

# 3) Multiple passwords
python password_generator.py -l 16 -n 5

# 4) Exclude symbols
python password_generator.py --no-symbols

# 5) Include ambiguous characters (O, 0, l, 1, |, `)
python password_generator.py --include-ambiguous
```

## 🧠 How It Works
- Builds character pools based on selected options
- Ensures at least **one character from each enabled pool**
- Fills the rest from the combined pool
- Shuffles securely so positions are unpredictable

## 📁 Project Structure
```
password-generator/
├── password_generator.py
├── README.md
├── LICENSE
└── .gitignore
```

## 🧭 Next Steps (Nice-to-Have Upgrades)
- Add **unit tests** (e.g., `pytest`) to verify length and character composition
- Add a **strength meter** or entropy estimate
- Create a **simple GUI** (Tkinter) or a web version (Flask)
- Package it so it can be installed with `pip`

---

**Author:** Wayne O’Reilly  
**License:** MIT
