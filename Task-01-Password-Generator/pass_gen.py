import secrets
import string

letters = string.ascii_letters
numbers = string.digits
symbols = "@#$%&*!"

all_char = letters + numbers + symbols


def generate_password(length):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    # Include every character type
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(numbers),
        secrets.choice(symbols)
    ]

    # Generate remaining characters
    for i in range(length - 4):
        password.append(secrets.choice(all_char))

    # Shuffle password characters
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def main():
    print("=== Password Generator ===")

    while True:
        try:
            pass_len = int(input("Enter password length (minimum 4): "))

            if pass_len < 4:
                print("Please enter a length of at least 4.")
                continue

        except ValueError:
            print("Please enter a valid integer.")
            continue

        if pass_len < 12:
            print("Tip: Use at least 12 characters for a stronger password.")

        print("Generated password:", generate_password(pass_len))

        while True:
            choice = input("Generate another password? (y/n): ").strip().lower()

            if choice in ("y", "n"):
                break

            print("Please enter y or n.")

        if choice == "n":
            print("Thank you!")
            break


if __name__ == "__main__":
    main()