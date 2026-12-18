import getpass
import string

def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    return 0

def has_lowercase(pw):
    return any(c.islower() for c in pw)

def has_uppercase(pw):
    return any(c.isupper() for c in pw)

def has_digit(pw):
    return any(c.isdigit() for c in pw)

def has_symbol(pw):
    return any(c in string.punctuation for c in pw)

def evaluate_password(pw):
    score = 0
    tips = []

    # 1. Check length
    length_score = check_length(pw)
    score += length_score
    if length_score == 0:
        tips.append("Make the password at least 8 characters long (12+ recommended).")
    elif length_score == 1:
        tips.append("Increase length to 12 or more characters for a stronger rating.")

    # 2. Check character variety
    if has_lowercase(pw):
        score += 1
    else:
        tips.append("Add at least one lowercase letter.")

    if has_uppercase(pw):
        score += 1
    else:
        tips.append("Add at least one uppercase letter.")

    if has_digit(pw):
        score += 1
    else:
        tips.append("Add at least one number.")

    if has_symbol(pw):
        score += 1
    else:
        tips.append("Add at least one symbol (e.g., !, @, #, $).")

    # 3. Map total score (max 6) to rating
    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    return rating, score, tips

def main():
    print("--- PassGuard Password Strength Checker ---")
    # getpass hides user input on the screen
    password = getpass.getpass("Enter a test password to evaluate: ")

    rating, score, tips = evaluate_password(password)

    print(f"\nRating: {rating} (Score: {score}/6)")
    
    if tips:
        print("\nTips to improve:")
        for tip in tips:
            print(f"- {tip}")
    else:
        print("Great job! Your password meets all strength rules.")

if __name__ == "__main__":
    main()
