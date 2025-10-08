import random
import string

def generate_password(length, use_letters=True, use_digits=True, use_symbols=True):
    """Generate a random password based on user preferences."""
    characters = ""
    
    if use_letters:
        characters += string.ascii_letters  # A-Z, a-z
    if use_digits:
        characters += string.digits         # 0-9
    if use_symbols:
        characters += string.punctuation    # special characters

    if not characters:
        raise ValueError("No character set selected!")

    return ''.join(random.choice(characters) for _ in range(length))

def main():
    print("=== Random Password Generator ===")

    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Password length must be positive!")
            return

        use_letters = input("Include letters? (y/n): ").lower() == "y"
        use_digits = input("Include digits? (y/n): ").lower() == "y"
        use_symbols = input("Include symbols? (y/n): ").lower() == "y"

        password = generate_password(length, use_letters, use_digits, use_symbols)
        print(f"\nGenerated Password: {password}")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

if __name__ == "__main__":
    main()
