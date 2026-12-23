
import getpass


def check_length(pw):
    if len(pw) >= 16:
        return 3
    elif len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    return 0


def check_lowercase(pw):
    return any(c.islower() for c in pw)


def check_uppercase(pw):
    return any(c.isupper() for c in pw)


def check_digits(pw):
    return any(c.isdigit() for c in pw)


def check_symbols(pw):
    return any(not c.isalnum() for c in pw)


def evaluate_password(pw):
    score = check_length(pw)

    checks = {
        "Lowercase letters": check_lowercase(pw),
        "Uppercase letters": check_uppercase(pw),
        "Numbers": check_digits(pw),
        "Symbols": check_symbols(pw)
    }

    for passed in checks.values():
        if passed:
            score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, checks


def main():
    print("===== PASSGUARD =====")

    pw = getpass.getpass("Enter a sample password: ")

    score, strength, checks = evaluate_password(pw)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 7")

    print("\nSecurity Checks:")

    if check_length(pw) == 0:
        print("- Increase password length to at least 8 characters.")
    elif check_length(pw) < 3:
        print("- Consider using a longer password (16+ characters).")

    for rule, passed in checks.items():
        if passed:
            print("[+] ", rule, "OK")
        else:
            print("[-] Add ", rule)


if __name__ == "__main__":
    main()
