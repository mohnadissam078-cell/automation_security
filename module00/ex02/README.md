# Password Validator – Module00/ex02

## Description

This project is a simple Python program that checks whether a password meets two requirements.

## Mandatory Requirements

- Use made-up passwords only.
- The password must contain at least 12 characters.
- The password must contain at least one digit.
- Both conditions must be satisfied.
- Display only the final verdict.

## How It Works

1. Read the password using `input()`.
2. Check the password length using `len()`.
3. Loop through the password characters.
4. Use `isdigit()` to check for a digit.
5. Use `break` when a digit is found.
6. Check both conditions using `and`.
7. Print `Valid` or `Invalid`.

## How to Run

```bash
python3 policy.py
```

## Testing

```bash
printf "abcdefghijk1\n" | python3 password.py
```

Expected output:

```text
Valid
```

## Test Cases

| Input | Expected Output |
|---|---|
| abcdefghijk1 | Valid |
| abcdefghijkl | Invalid |
| abc123 | Invalid |
| 123456789012 | Valid |
| abcdefghij1 | Invalid |
| Empty input | Invalid |

## Concepts Used

- Strings
- Boolean variables
- Conditional statements
- For loops
- len()
- isdigit()
- break
- Logical operators

## Dependencies

Python 3 is required. No external libraries or database are needed.
