import re

def check_password_strength(password):
    # Define rules
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Collect errors
    errors = {
        'length': length_error,
        'digit': digit_error,
        'uppercase': uppercase_error,
        'lowercase': lowercase_error,
        'symbol': symbol_error,
    }

    # Check overall strength
    if not any(errors.values()):
        strength = "Strong ✅"
    elif sum(errors.values()) <= 2:
        strength = "Moderate ⚠️"
    else:
        strength = "Weak ❌"

    return strength, errors


# Run program
if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, errors = check_password_strength(pwd)

    print(f"\nPassword Strength: {strength}")
    print("Checks:")
    for check, failed in errors.items():
        print(f" - {check}: {'❌ Failed' if failed else '✔ Passed'}")
