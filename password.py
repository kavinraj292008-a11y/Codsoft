import string
import secrets

def generate_password(length, use_uppercase, use_numbers, use_specials):
    # Always include lowercase letters as the base
    character_pool = string.ascii_lowercase
    
    # Add optional character sets based on user preference
    if use_uppercase:
        character_pool += string.ascii_uppercase
    if use_numbers:
        character_pool += string.digits
    if use_specials:
        character_pool += string.punctuation

    # Guard rail: If the user managed to say no to everything, default to lowercase
    if not character_pool:
        character_pool = string.ascii_lowercase

    # Securely choose random characters from the pool
    password = ''.join(secrets.choice(character_pool) for _ in range(length))
    return password

def main():
    print("--- Welcome to the Secure Password Generator ---")
    
    # 1. Get and validate password length
    while True:
        try:
            length = int(input("Enter the desired password length (minimum 4): "))
            if length < 4:
                print("For security, a minimum length of 4 is required.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    # 2. Get complexity preferences
    print("\nConfigure password complexity (y/n):")
    include_upper = input("Include uppercase letters? (A-Z): ").strip().lower() == 'y'
    include_digits = input("Include numbers? (0-9): ").strip().lower() == 'y'
    include_special = input("Include special characters? (!@#$): ").strip().lower() == 'y'

    # 3. Generate the password
    generated_password = generate_password(length, include_upper, include_digits, include_special)

    # 4. Display the result
    print("\n" + "="*40)
    print(f"Your Generated Password: {generated_password}")
    print("="*40)

if __name__ == "__main__":
    main()