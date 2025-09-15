"""
Password Authenticator Demo Script

This script demonstrates all the features of the password authenticator
in an interactive command-line interface.
"""

from password_authenticator import PasswordAuthenticator
import getpass
import sys


def print_header():
    """Print a nice header for the demo."""
    print("=" * 60)
    print(" PASSWORD AUTHENTICATOR DEMO")
    print("=" * 60)
    print()


def print_menu():
    """Print the main menu options."""
    print("\n MAIN MENU:")
    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    print("3. Register New User")
    print("4. Login User")
    print("5. Change Password")
    print("6. View User Info")
    print("7. List All Users")
    print("8. Run Demo Tests")
    print("9. Exit")
    print("-" * 40)


def check_password_strength_demo(auth):
    """Demo password strength checking."""
    print("\n PASSWORD STRENGTH CHECKER")
    print("-" * 30)
    
    password = getpass.getpass("Enter password to check: ")
    if not password:
        print(" No password entered!")
        return
    
    strength = auth.check_password_strength(password)
    
    print(f"\n ANALYSIS RESULTS:")
    print(f"   Score: {strength['score']}/100")
    print(f"   Strong: {'Yes' if strength['is_strong'] else ' No'}")
    print(f"   Length: {strength['length']} characters")
    
    print(f"\n REQUIREMENTS MET:")
    for req, met in strength['requirements_met'].items():
        status = "✅" if met else "❌"
        print(f"   {status} {req.replace('_', ' ').title()}")
    
    if strength['suggestions']:
        print(f"\n SUGGESTIONS:")
        for suggestion in strength['suggestions']:
            print(f"   • {suggestion}")


def generate_password_demo(auth):
    """Demo password generation."""
    print("\n PASSWORD GENERATOR")
    print("-" * 25)
    
    try:
        length = input("Enter password length (default 16): ").strip()
        length = int(length) if length else 16
        
        if length < 8:
            print("  Minimum length is 8 characters. Using 8.")
            length = 8
        elif length > 50:
            print(" Maximum length is 50 characters. Using 50.")
            length = 50
        
        password = auth.generate_strong_password(length)
        strength = auth.check_password_strength(password)
        
        print(f"\n GENERATED PASSWORD:")
        print(f"   Password: {password}")
        print(f"   Length: {len(password)} characters")
        print(f"   Strength: {strength['score']}/100")
        print(f"   Strong: {' Yes' if strength['is_strong'] else ' No'}")
        
    except ValueError:
        print(" Invalid length! Using default length of 16.")
        password = auth.generate_strong_password(16)
        print(f"\n GENERATED PASSWORD: {password}")


def register_user_demo(auth):
    """Demo user registration."""
    print("\n USER REGISTRATION")
    print("-" * 20)
    
    username = input("Enter username: ").strip()
    if not username:
        print(" Username is required!")
        return
    
    email = input("Enter email: ").strip()
    if not email:
        print(" Email is required!")
        return
    
    password = getpass.getpass("Enter password: ")
    if not password:
        print(" Password is required!")
        return
    
    confirm_password = getpass.getpass("Confirm password: ")
    if password != confirm_password:
        print(" Passwords don't match!")
        return
    
    print("\n Registering user...")
    result = auth.register_user(username, email, password)
    
    if result['success']:
        print(f" {result['message']}")
        if 'strength_analysis' in result:
            strength = result['strength_analysis']
            print(f"   Password strength: {strength['score']}/100")
    else:
        print(f" {result['message']}")
        if 'strength_analysis' in result:
            print("\n Password strength analysis:")
            strength = result['strength_analysis']
            for suggestion in strength['suggestions']:
                print(f"   • {suggestion}")


def login_user_demo(auth):
    """Demo user login."""
    print("\n USER LOGIN")
    print("-" * 12)
    
    username = input("Enter username: ").strip()
    if not username:
        print(" Username is required!")
        return
    
    password = getpass.getpass("Enter password: ")
    if not password:
        print(" Password is required!")
        return
    
    print("\n Authenticating...")
    result = auth.login_user(username, password)
    
    if result['success']:
        print(f" {result['message']}")
        user = result['user']
        print(f"\n USER INFORMATION:")
        print(f"   Username: {user['username']}")
        print(f"   Email: {user['email']}")
        print(f"   Created: {user['created_at']}")
        print(f"   Last Login: {user['last_login'] or 'Never'}")
    else:
        print(f" {result['message']}")


def change_password_demo(auth):
    """Demo password change."""
    print("\n CHANGE PASSWORD")
    print("-" * 18)
    
    username = input("Enter username: ").strip()
    if not username:
        print(" Username is required!")
        return
    
    old_password = getpass.getpass("Enter current password: ")
    if not old_password:
        print(" Current password is required!")
        return
    
    new_password = getpass.getpass("Enter new password: ")
    if not new_password:
        print(" New password is required!")
        return
    
    confirm_password = getpass.getpass("Confirm new password: ")
    if new_password != confirm_password:
        print(" New passwords don't match!")
        return
    
    print("\n Changing password...")
    result = auth.change_password(username, old_password, new_password)
    
    if result['success']:
        print(f" {result['message']}")
        if 'strength_analysis' in result:
            strength = result['strength_analysis']
            print(f"   New password strength: {strength['score']}/100")
    else:
        print(f" {result['message']}")
        if 'strength_analysis' in result:
            print("\n Password strength analysis:")
            strength = result['strength_analysis']
            for suggestion in strength['suggestions']:
                print(f"   • {suggestion}")


def view_user_info_demo(auth):
    """Demo viewing user info."""
    print("\n VIEW USER INFO")
    print("-" * 18)
    
    username = input("Enter username: ").strip()
    if not username:
        print(" Username is required!")
        return
    
    user_info = auth.get_user_info(username)
    
    if user_info:
        print(f"\n👤 USER INFORMATION:")
        print(f"   Username: {user_info['username']}")
        print(f"   Email: {user_info['email']}")
        print(f"   Created: {user_info['created_at']}")
        print(f"   Last Login: {user_info['last_login'] or 'Never'}")
    else:
        print(" User not found!")


def list_users_demo(auth):
    """Demo listing all users."""
    print("\n ALL USERS")
    print("-" * 12)
    
    users = auth.get_all_users()
    
    if users:
        print(f"\n👥 FOUND {len(users)} USER(S):")
        for i, user in enumerate(users, 1):
            print(f"\n   {i}. {user['username']}")
            print(f"      Email: {user['email']}")
            print(f"      Created: {user['created_at']}")
            print(f"      Last Login: {user['last_login'] or 'Never'}")
    else:
        print(" No users found!")


def run_demo_tests(auth):
    """Run automated demo tests."""
    print("\n RUNNING DEMO TESTS")
    print("-" * 22)
    
    test_passwords = [
        "password123",
        "Password123!",
        "MyStr0ng!P@ssw0rd",
        "weak",
        "12345678"
    ]
    
    print("\n1️⃣ PASSWORD STRENGTH TESTS:")
    print("-" * 30)
    for pwd in test_passwords:
        strength = auth.check_password_strength(pwd)
        status = " Strong" if strength['is_strong'] else " Weak"
        print(f"   '{pwd}' → {strength['score']}/100 ({status})")
    
    print("\n2️⃣ PASSWORD GENERATION TESTS:")
    print("-" * 35)
    for i in range(3):
        pwd = auth.generate_strong_password(12)
        strength = auth.check_password_strength(pwd)
        status = " Strong" if strength['is_strong'] else " Weak"
        print(f"   Generated: {pwd} → {strength['score']}/100 ({status})")
    
    print("\n3️ USER REGISTRATION TESTS:")
    print("-" * 32)
    
    # Test user registration
    test_user = "demo_user"
    test_email = "demo@example.com"
    test_password = "DemoP@ssw0rd123!"
    
    # Clean up if user exists
    if test_user in auth.users:
        del auth.users[test_user]
    
    result = auth.register_user(test_user, test_email, test_password)
    print(f"   Registration: {' Success' if result['success'] else ' Failed'}")
    
    if result['success']:
        print("\n USER LOGIN TESTS:")
        print("-" * 22)
        
        # Test correct login
        login_result = auth.login_user(test_user, test_password)
        print(f"   Correct login: {' Success' if login_result['success'] else ' Failed'}")
        
        # Test incorrect login
        wrong_login = auth.login_user(test_user, "wrong_password")
        print(f"   Wrong password: {' Correctly rejected' if not wrong_login['success'] else ' Should have failed'}")
        
        print("\n PASSWORD CHANGE TESTS:")
        print("-" * 30)
        
        new_password = "NewStr0ng!P@ssw0rd456"
        change_result = auth.change_password(test_user, test_password, new_password)
        print(f"   Password change: {' Success' if change_result['success'] else ' Failed'}")
        
        if change_result['success']:
            # Test login with new password
            new_login = auth.login_user(test_user, new_password)
            print(f"   Login with new password: {' Success' if new_login['success'] else ' Failed'}")
    
    print("\n DEMO TESTS COMPLETED!")


def main():
    """Main demo function."""
    print_header()
    
    # Create authenticator instance
    auth = PasswordAuthenticator()
    
    print("Welcome to the Password Authenticator Demo!")
    print("This interactive demo will show you all the features.")
    
    while True:
        print_menu()
        
        try:
            choice = input("Enter your choice (1-9): ").strip()
            
            if choice == '1':
                check_password_strength_demo(auth)
            elif choice == '2':
                generate_password_demo(auth)
            elif choice == '3':
                register_user_demo(auth)
            elif choice == '4':
                login_user_demo(auth)
            elif choice == '5':
                change_password_demo(auth)
            elif choice == '6':
                view_user_info_demo(auth)
            elif choice == '7':
                list_users_demo(auth)
            elif choice == '8':
                run_demo_tests(auth)
            elif choice == '9':
                print("\n Thanks for using the Password Authenticator Demo!")
                print("   Goodbye! ")
                break
            else:
                print(" Invalid choice! Please enter 1-9.")
                
        except KeyboardInterrupt:
            print("\n\n Demo interrupted. Goodbye! ")
            break
        except Exception as e:
            print(f"\n An error occurred: {e}")
            print("   Please try again.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
