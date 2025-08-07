import random
import string
import time
import sys

def get_password_requirements():
    """Get password requirements from user"""
    while True:
        try:
            length = int(input("Enter the desired password length (4-32): ").strip())
            if 4 <= length <= 32:
                break
            print("Password length must be between 4 and 32 characters.")
        except ValueError:
            print("Please enter a valid number.")
    
    include_uppercase = input("Include uppercase letters? (yes/no): ").strip().lower()
    include_special = input("Include special characters? (yes/no): ").strip().lower()
    include_digits = input("Include digits? (yes/no): ").strip().lower()
    
    return length, include_uppercase, include_special, include_digits

def generate_password(length, include_uppercase, include_special, include_digits):
    """Generate a random password with specified requirements"""
    lower = string.ascii_lowercase
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else ""
    special = string.punctuation if include_special == "yes" else ""
    digits = string.digits if include_digits == "yes" else ""
    all_characters = lower + uppercase + special + digits 
    
    # Ensure at least one of each selected character type is included
    required_characters = []
    if include_uppercase == "yes":
        required_characters.append(random.choice(uppercase))
    if include_special == "yes":
        required_characters.append(random.choice(special))
    if include_digits == "yes":
        required_characters.append(random.choice(digits))
        
    remaining_length = length - len(required_characters)
    password = required_characters
    
    for _ in range(remaining_length):
        character = random.choice(all_characters)
        password.append(character)
    
    random.shuffle(password)
    return "".join(password)

def display_password(password, display_time):
    """Display the password for a limited time"""
    print("\nHere's your password. Memorize it!")
    print("\n" + password + "\n")
    time.sleep(display_time)
    # Clear the screen by printing many newlines
    print("\n" * 100)
    print("Time's up! The password has been hidden.")

def memory_test(original_password):
    """Test if the user can remember the password"""
    attempts = 3
    while attempts > 0:
        user_input = input(f"\nEnter the password ({attempts} attempts remaining): ").strip()
        if user_input == original_password:
            return True
        else:
            print("Incorrect! Try again.")
            attempts -= 1
    return False

def difficulty_settings():
    """Let user choose difficulty level"""
    print("\nChoose difficulty level:")
    print("1. Easy (16 chars, 10 sec, all char types)")
    print("2. Medium (12 chars, 7 sec, all char types)")
    print("3. Hard (8 chars, 5 sec, all char types)")
    print("4. Expert (12 chars, 5 sec, no punctuation)")
    print("5. Custom (choose your own parameters)")
    
    while True:
        choice = input("Enter your choice (1-5): ")
        if choice in ['1', '2', '3', '4', '5']:
            return int(choice)
        print("Invalid choice. Please enter 1-5.")

def main_menu():
    """Display main menu and get user choice"""
    print("\nPassword Utility Menu:")
    print("1. Generate a password (no memory challenge)")
    print("2. Play Password Memory Challenge")
    print("3. Exit")
    
    while True:
        choice = input("Enter your choice (1-3): ")
        if choice in ['1', '2', '3']:
            return int(choice)
        print("Invalid choice. Please enter 1-3.")

def main():
    print("Welcome to the Enhanced Password Utility!")
    
    while True:
        choice = main_menu()
        
        if choice == 1:  # Simple password generation
            print("\nPassword Generation Mode")
            length, include_uppercase, include_special, include_digits = get_password_requirements()
            password = generate_password(length, include_uppercase, include_special, include_digits)
            print("\nGenerated Password:", password)
            
        elif choice == 2:  # Memory challenge game
            print("\nPassword Memory Challenge Mode")
            difficulty = difficulty_settings()
            
            if difficulty == 1:  # Easy
                length, display_time = 16, 10
                include_uppercase, include_special, include_digits = "yes", "yes", "yes"
            elif difficulty == 2:  # Medium
                length, display_time = 12, 7
                include_uppercase, include_special, include_digits = "yes", "yes", "yes"
            elif difficulty == 3:  # Hard
                length, display_time = 8, 5
                include_uppercase, include_special, include_digits = "yes", "yes", "yes"
            elif difficulty == 4:  # Expert
                length, display_time = 12, 5
                include_uppercase, include_special, include_digits = "yes", "no", "yes"
            else:  # Custom
                print("\nCustom Password Requirements:")
                length, include_uppercase, include_special, include_digits = get_password_requirements()
                display_time = float(input("Enter display time in seconds (3-20): "))
            
            password = generate_password(length, include_uppercase, include_special, include_digits)
            display_password(password, display_time)
            
            if memory_test(password):
                print("\nCongratulations! You remembered the password correctly!")
            else:
                print(f"\nGame over! The correct password was: {password}")
        
        else:  # Exit
            print("\nThanks for using the Password Utility! Goodbye!")
            break
        
        if choice in [1, 2]:
            input("\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    main()