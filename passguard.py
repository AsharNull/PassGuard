
import getpass
import math
import re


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


def calculate_entropy(pw):
    pool_size = 0

    if check_lowercase(pw):
        pool_size += 26

    if check_uppercase(pw):
        pool_size += 26

    if check_digits(pw):
        pool_size += 10

    if check_symbols(pw):
        pool_size += 32

    if pool_size == 0:
        return 0

    return round(len(pw) * math.log2(pool_size), 2)


def check_common_password(pw):
    try:
        with open("common.txt", "r") as file:
            common_passwords = file.read().splitlines()

        password = pw.lower()

        for word in common_passwords:
            word = word.strip().lower()

            if word and word in password:
                return True

        return False

    except FileNotFoundError:
        print("Warning: common.txt not found!")
        return False


def check_year(pw):
    return bool(re.search(r"19\d{2}|20\d{2}", pw))


def check_keyboard_sequence(pw):
    patterns = [
        "qwerty",
        "asdf",
        "zxcv",
        "1234",
        "abcd"
    ]

    password = pw.lower()

    return any(pattern in password for pattern in patterns)


def check_repeated_characters(pw):
    for i in range(len(pw) - 2):
        if pw[i] == pw[i + 1] == pw[i + 2]:
            return True

    return False


def evaluate_password(pw):

    score = check_length(pw)

    entropy = calculate_entropy(pw)

    common = check_common_password(pw)
    year = check_year(pw)
    keyboard = check_keyboard_sequence(pw)
    repeated = check_repeated_characters(pw)

    checks = {
        "Lowercase letters": check_lowercase(pw),
        "Uppercase letters": check_uppercase(pw),
        "Numbers": check_digits(pw),
        "Symbols": check_symbols(pw),
        "Common password": not common,
        "Year pattern": not year,
        "Keyboard sequence": not keyboard,
        "Repeated characters": not repeated
    }

    for rule in list(checks.keys())[:4]:
        if checks[rule]:
            score += 1

    if common:
        score -= 3

    if year:
        score -= 1

    if keyboard:
        score -= 1

    if repeated:
        score -= 1

    score = max(0, min(score, 7))

    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, checks, entropy


def main():

    print("===== PASSGUARD =====")

    pw = getpass.getpass("Enter a sample password: ")

    score, strength, checks, entropy = evaluate_password(pw)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 7")
    print("Estimated Entropy:", entropy, "bits")

    print("\nSecurity Checks:")

    if check_length(pw) == 0:
        print("- Increase password length to at least 8 characters.")
    elif check_length(pw) < 3:
        print("- Consider using a longer password (16+ characters).")

    for rule, passed in checks.items():
        if passed:
            print("[+] ", rule, "OK")
        else:
            print("[-] ", rule, "Detected / Missing")


if __name__ == "__main__":
    main()
