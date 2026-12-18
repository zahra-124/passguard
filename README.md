# PassGuard - Command-Line Password Strength Checker

A beginner cybersecurity Python tool that evaluates password strength based on length and character variety, then provides actionable tips to make weak passwords stronger.

---

## Legal & Ethical Disclaimer
**Important:** Scanning, testing, or attacking systems you do not own or have explicit written permission to test is illegal. This project is strictly for educational purposes and runs locally on your own machine to evaluate sample passwords.

---

## Features & Security Concepts
* **Hidden Terminal Input (`getpass`):** Uses Python's built-in `getpass` module so passwords are never visible on screen (or shoulder-surfed) while typing.
* **Zero Password Storage:** Evaluates the password in memory and prints only the score and improvement tips—never echoing or saving the actual password.
* **Modular Rule Checks:** Breaks each security rule into its own single-purpose function for clean, readable code.

---

## How the Scoring Works (Out of 6 Points)

| Rule | Function | Points Awarded |
| :--- | :--- | :--- |
| **Length (12+ chars)** | `check_length(pw)` | +2 points |
| **Length (8–11 chars)** | `check_length(pw)` | +1 point |
| **Lowercase (`a-z`)** | `has_lowercase(pw)` | +1 point |
| **Uppercase (`A-Z`)** | `has_uppercase(pw)` | +1 point |
| **Numbers (`0-9`)** | `has_digit(pw)` | +1 point |
| **Symbols (`!@$...`)** | `has_symbol(pw)` | +1 point |

### Final Rating Scale
* **0 – 2 Points:** `Weak`
* **3 – 4 Points:** `Medium`
* **5 – 6 Points:** `Strong`

---

## Project Structure
```text
passguard/
├── venv/            # Local Python virtual environment (ignored by Git)
├── .gitignore       # Tells Git to ignore venv/
├── passguard.py     # Main Python script with scoring functions
└── README.md        # Project documentation and ethical disclaimer
```

---

## How to Run This Project Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/zahra-124/passguard.git
   cd passguard
   ```

2. **Create and activate a virtual environment (Windows PowerShell):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Run the script:**
   ```powershell
   python passguard.py
   ```
   *(Note: When prompted for a password, your typing will be completely invisible. Type a sample password and press **Enter**).*

---

## Example Output

**Testing a weak password (`abc123`):**
```text
--- PassGuard Password Strength Checker ---
Enter a test password to evaluate:

Rating: Weak (Score: 2/6)

Tips to improve:
- Make the password at least 8 characters long (12+ recommended).
- Add at least one uppercase letter.
- Add at least one symbol (e.g., !, @, #, \$).
```

---

## Key Python Concepts Learned
* **Variables & String Methods:** Using `len()`, `.islower()`, `.isupper()`, `.isdigit()`, and `string.punctuation` to inspect characters.
* **Lists & `.append()`:** Collecting feedback tips dynamically whenever a password fails a check.
* **`for` Loops & `any()`:** Checking every character in a string one by one.
* **Functions (`def` & `return`):** Passing inputs into reusable blocks of code and returning scores or `True`/`False` results.
