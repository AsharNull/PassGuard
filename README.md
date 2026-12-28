
# PassGuard 🔐

PassGuard is a Python-based password strength checker that evaluates password security using multiple checks.

## Features

- Password length evaluation
- Lowercase and uppercase detection
- Number and symbol detection
- Estimated entropy calculation
- Common password detection using `common.txt`
- Year pattern detection
- Keyboard sequence detection
- Repeated character detection
- Hidden password input using `getpass`
- Automated testing with pytest

## Technologies Used

- Python
- Regular Expressions
- Math Module
- Pytest
- Git & GitHub

## Project Structure

```text
PassGuard/
├── passguard.py
├── common.txt
├── test_passguard.py
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AsharNull/PassGuard.git
cd PassGuard
```

## Run PassGuard

```bash
python passguard.py
```

## Run Tests

Install pytest if needed:

```bash
pip install pytest
```

Run:

```bash
pytest -v
```

## Entropy Calculation

PassGuard estimates theoretical password entropy using:

`Entropy = Length × log2(Character Pool Size)`

This is an estimate and does not represent a complete password-cracking simulation.

## Testing

The project currently includes 13 automated tests covering password length, character types, entropy, common passwords, and pattern detection.

## Disclaimer

PassGuard is an educational project. Its checks provide a basic estimate of password strength, not a guarantee of security.

## Developer

**AsharNull**

GitHub: https://github.com/AsharNull


