import bcrypt
import re
import secrets
import string
from datetime import datetime, timedelta
from typing import Dict, Optional, Tuple
import json
import os


class PasswordAuthenticator:
    """
    A comprehensive password authentication system with hashing, verification,
    strength checking, and user management capabilities.
    """
    
    def __init__(self, data_file="users_data.json"):
        self.users = {}  # In-memory storage
        self.data_file = data_file
        self.min_password_length = 8
        self.require_uppercase = True
        self.require_lowercase = True
        self.require_numbers = True
        self.require_special_chars = True
        self.special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Load existing user data
        self.load_users()
    
    def load_users(self):
        """Load users from JSON file."""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    self.users = json.load(f)
                print(f"Loaded {len(self.users)} users from {self.data_file}")
            else:
                print(f"No existing data file found. Starting with empty user database.")
        except Exception as e:
            print(f"Error loading user data: {e}")
            self.users = {}
    
    def save_users(self):
        """Save users to JSON file."""
        try:
            with open(self.data_file, 'w') as f:
                json.dump(self.users, f, indent=2)
            print(f"Saved {len(self.users)} users to {self.data_file}")
        except Exception as e:
            print(f"Error saving user data: {e}")
    
    def hash_password(self, password: str) -> str:
        """
        Hash a password using bcrypt with a random salt.
        
        Args:
            password (str): The plain text password to hash
            
        Returns:
            str: The hashed password
        """
        if not password:
            raise ValueError("Password cannot be empty")
        
        # Generate a salt and hash the password
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, password: str, hashed_password: str) -> bool:
        """
        Verify a password against its hash.
        
        Args:
            password (str): The plain text password to verify
            hashed_password (str): The stored hashed password
            
        Returns:
            bool: True if password matches, False otherwise
        """
        try:
            return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
        except Exception:
            return False
    
    def check_password_strength(self, password: str) -> Dict[str, any]:
        """
        Check password strength and return detailed analysis.
        
        Args:
            password (str): The password to analyze
            
        Returns:
            Dict: Analysis results including score, requirements met, and suggestions
        """
        if not password:
            return {
                'score': 0,
                'is_strong': False,
                'requirements_met': {},
                'suggestions': ['Password cannot be empty']
            }
        
        requirements = {
            'length': len(password) >= self.min_password_length,
            'uppercase': bool(re.search(r'[A-Z]', password)),
            'lowercase': bool(re.search(r'[a-z]', password)),
            'numbers': bool(re.search(r'\d', password)),
            'special_chars': bool(re.search(f'[{re.escape(self.special_chars)}]', password)),
            'no_common_patterns': not self._has_common_patterns(password),
            'no_repeating_chars': not self._has_repeating_chars(password)
        }
        
        # Calculate score (0-100)
        score = 0
        if requirements['length']:
            score += 20
        if requirements['uppercase']:
            score += 15
        if requirements['lowercase']:
            score += 15
        if requirements['numbers']:
            score += 15
        if requirements['special_chars']:
            score += 15
        if requirements['no_common_patterns']:
            score += 10
        if requirements['no_repeating_chars']:
            score += 10
        
        # Additional length bonus
        if len(password) > 12:
            score += 5
        if len(password) > 16:
            score += 5
        
        suggestions = []
        if not requirements['length']:
            suggestions.append(f"Password should be at least {self.min_password_length} characters long")
        if not requirements['uppercase']:
            suggestions.append("Add uppercase letters")
        if not requirements['lowercase']:
            suggestions.append("Add lowercase letters")
        if not requirements['numbers']:
            suggestions.append("Add numbers")
        if not requirements['special_chars']:
            suggestions.append(f"Add special characters ({self.special_chars})")
        if not requirements['no_common_patterns']:
            suggestions.append("Avoid common patterns like '123', 'abc', 'qwe'")
        if not requirements['no_repeating_chars']:
            suggestions.append("Avoid repeating characters")
        
        return {
            'score': min(score, 100),
            'is_strong': score >= 70,
            'requirements_met': requirements,
            'suggestions': suggestions,
            'length': len(password)
        }
    
    def _has_common_patterns(self, password: str) -> bool:
        """Check for common weak patterns in password."""
        common_patterns = [
            '123', 'abc', 'qwe', 'asd', 'zxc',
            'password', 'admin', 'user', 'login',
            '111', '000', 'aaa', 'qqq'
        ]
        password_lower = password.lower()
        return any(pattern in password_lower for pattern in common_patterns)
    
    def _has_repeating_chars(self, password: str) -> bool:
        """Check for repeating characters (3 or more in a row)."""
        for i in range(len(password) - 2):
            if password[i] == password[i+1] == password[i+2]:
                return True
        return False
    
    def generate_strong_password(self, length: int = 16) -> str:
        """
        Generate a cryptographically secure password.
        
        Args:
            length (int): Desired password length (minimum 8)
            
        Returns:
            str: A strong password
        """
        if length < 8:
            length = 8
        
        # Ensure we have at least one of each required character type
        password = [
            secrets.choice(string.ascii_uppercase),
            secrets.choice(string.ascii_lowercase),
            secrets.choice(string.digits),
            secrets.choice(self.special_chars)
        ]
        
        # Fill the rest with random characters
        all_chars = string.ascii_letters + string.digits + self.special_chars
        for _ in range(length - 4):
            password.append(secrets.choice(all_chars))
        
        # Shuffle the password
        secrets.SystemRandom().shuffle(password)
        return ''.join(password)
    
    def register_user(self, username: str, email: str, password: str) -> Dict[str, any]:
        """
        Register a new user.
        
        Args:
            username (str): Unique username
            email (str): User's email address
            password (str): Plain text password
            
        Returns:
            Dict: Registration result with success status and message
        """
        # Validate inputs
        if not username or not email or not password:
            return {
                'success': False,
                'message': 'Username, email, and password are required'
            }
        
        # Check if user already exists
        if username in self.users:
            return {
                'success': False,
                'message': 'Username already exists'
            }
        
        # Check email format
        if not self._is_valid_email(email):
            return {
                'success': False,
                'message': 'Invalid email format. Please enter a valid email address.'
            }
        
        # Check if email already exists
        if self._email_exists(email):
            return {
                'success': False,
                'message': 'Email address is already registered. Please use a different email.'
            }
        
        # Check password strength
        strength = self.check_password_strength(password)
        if not strength['is_strong']:
            return {
                'success': False,
                'message': 'Password is too weak',
                'strength_analysis': strength
            }
        
        # Hash password and store user
        hashed_password = self.hash_password(password)
        self.users[username] = {
            'username': username,
            'email': email.strip().lower(),  # Normalize email storage
            'password_hash': hashed_password,
            'created_at': datetime.now().isoformat(),
            'last_login': None,
            'login_attempts': 0,
            'locked_until': None
        }
        
        # Save users to file
        self.save_users()
        
        return {
            'success': True,
            'message': 'User registered successfully',
            'strength_analysis': strength
        }
    
    def login_user(self, username: str, password: str) -> Dict[str, any]:
        """
        Authenticate a user login.
        
        Args:
            username (str): Username
            password (str): Plain text password
            
        Returns:
            Dict: Login result with success status and user info
        """
        if username not in self.users:
            return {
                'success': False,
                'message': 'Invalid username or password'
            }
        
        user = self.users[username]
        
        # Check if account is locked
        if user['locked_until'] and datetime.now() < datetime.fromisoformat(user['locked_until']):
            return {
                'success': False,
                'message': 'Account is temporarily locked due to too many failed attempts'
            }
        
        # Verify password
        if self.verify_password(password, user['password_hash']):
            # Reset login attempts and update last login
            user['login_attempts'] = 0
            user['last_login'] = datetime.now().isoformat()
            user['locked_until'] = None
            
            # Save updated user data
            self.save_users()
            
            return {
                'success': True,
                'message': 'Login successful',
                'user': {
                    'username': user['username'],
                    'email': user['email'],
                    'created_at': user['created_at'],
                    'last_login': user['last_login']
                }
            }
        else:
            # Increment failed login attempts
            user['login_attempts'] += 1
            
            # Lock account after 5 failed attempts for 30 minutes
            if user['login_attempts'] >= 5:
                user['locked_until'] = (datetime.now() + timedelta(minutes=30)).isoformat()
                self.save_users()  # Save locked account status
                return {
                    'success': False,
                    'message': 'Account locked due to too many failed attempts. Try again in 30 minutes.'
                }
            
            # Save updated login attempts
            self.save_users()
            
            remaining_attempts = 5 - user['login_attempts']
            return {
                'success': False,
                'message': f'Invalid username or password. {remaining_attempts} attempts remaining.'
            }
    
    def change_password(self, username: str, old_password: str, new_password: str) -> Dict[str, any]:
        """
        Change user password.
        
        Args:
            username (str): Username
            old_password (str): Current password
            new_password (str): New password
            
        Returns:
            Dict: Password change result
        """
        if username not in self.users:
            return {
                'success': False,
                'message': 'User not found'
            }
        
        user = self.users[username]
        
        # Verify old password
        if not self.verify_password(old_password, user['password_hash']):
            return {
                'success': False,
                'message': 'Current password is incorrect'
            }
        
        # Check new password strength
        strength = self.check_password_strength(new_password)
        if not strength['is_strong']:
            return {
                'success': False,
                'message': 'New password is too weak',
                'strength_analysis': strength
            }
        
        # Update password
        user['password_hash'] = self.hash_password(new_password)
        
        # Save updated user data
        self.save_users()
        
        return {
            'success': True,
            'message': 'Password changed successfully',
            'strength_analysis': strength
        }
    
    def get_user_info(self, username: str) -> Optional[Dict]:
        """Get user information (without sensitive data)."""
        if username not in self.users:
            return None
        
        user = self.users[username]
        return {
            'username': user['username'],
            'email': user['email'],
            'created_at': user['created_at'],
            'last_login': user['last_login']
        }
    
    def _is_valid_email(self, email: str) -> bool:
        """
        Comprehensive email validation.
        
        Args:
            email (str): Email address to validate
            
        Returns:
            bool: True if email is valid, False otherwise
        """
        if not email or not isinstance(email, str):
            return False
        
        # Remove whitespace
        email = email.strip()
        
        # Check length (RFC 5321 limits local part to 64 chars, domain to 253 chars)
        if len(email) > 254 or len(email.split('@')[0]) > 64:
            return False
        
        # More comprehensive regex pattern
        pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9._-]*[a-zA-Z0-9])?@[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}$'
        
        if not re.match(pattern, email):
            return False
        
        # Additional checks
        local_part, domain = email.split('@')
        
        # Local part cannot start or end with dot
        if local_part.startswith('.') or local_part.endswith('.'):
            return False
        
        # Domain cannot start or end with dot or hyphen
        if domain.startswith('.') or domain.endswith('.') or domain.startswith('-') or domain.endswith('-'):
            return False
        
        # Domain must have at least one dot
        if '.' not in domain:
            return False
        
        # Check for consecutive dots
        if '..' in email:
            return False
        
        return True
    
    def _email_exists(self, email: str) -> bool:
        """
        Check if email already exists in the system.
        
        Args:
            email (str): Email address to check
            
        Returns:
            bool: True if email exists, False otherwise
        """
        email = email.strip().lower()  # Normalize email
        for user in self.users.values():
            if user['email'].strip().lower() == email:
                return True
        return False
    
    def get_all_users(self) -> list:
        """Get list of all users (for admin purposes)."""
        return [self.get_user_info(username) for username in self.users.keys()]


# Example usage and testing
if __name__ == "__main__":
    # Create authenticator instance
    auth = PasswordAuthenticator()
    
    print("=== Password Authenticator Demo ===\n")
    
    # Test password strength checking
    test_passwords = [
        "password123",
        "Password123!",
        "MyStr0ng!P@ssw0rd",
        "weak",
        "12345678"
    ]
    
    print("1. Password Strength Analysis:")
    print("-" * 40)
    for pwd in test_passwords:
        strength = auth.check_password_strength(pwd)
        print(f"Password: '{pwd}'")
        print(f"Score: {strength['score']}/100")
        print(f"Strong: {strength['is_strong']}")
        print(f"Suggestions: {', '.join(strength['suggestions'])}")
        print()
    
    # Test user registration
    print("2. User Registration:")
    print("-" * 40)
    reg_result = auth.register_user("john_doe", "john@example.com", "MyStr0ng!P@ssw0rd")
    print(f"Registration: {reg_result['message']}")
    print(f"Success: {reg_result['success']}")
    print()
    
    # Test user login
    print("3. User Login:")
    print("-" * 40)
    login_result = auth.login_user("john_doe", "MyStr0ng!P@ssw0rd")
    print(f"Login: {login_result['message']}")
    print(f"Success: {login_result['success']}")
    if login_result['success']:
        print(f"User info: {login_result['user']}")
    print()
    
    # Test password generation
    print("4. Strong Password Generation:")
    print("-" * 40)
    for i in range(3):
        strong_pwd = auth.generate_strong_password(12)
        strength = auth.check_password_strength(strong_pwd)
        print(f"Generated: {strong_pwd}")
        print(f"Strength: {strength['score']}/100")
        print()
