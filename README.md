# 🔐 Password Authenticator

A comprehensive Python-based password authentication system with modern security features, password strength checking, and a beautiful web interface.

## ✨ Features

- **Secure Password Hashing**: Uses bcrypt for industry-standard password hashing
- **Password Strength Analysis**: Real-time password strength checking with detailed feedback
- **User Management**: Complete user registration, login, and password change functionality
- **Account Security**: Login attempt limiting and account locking
- **Strong Password Generation**: Cryptographically secure password generation
- **Modern Web Interface**: Beautiful, responsive web UI with real-time feedback
- **RESTful API**: Complete API for integration with other applications

## 🚀 Quick Start

### Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and go to `http://localhost:5000`

### Command Line Usage

You can also use the password authenticator directly from the command line:

```bash
python password_authenticator.py
```

This will run a demo showing all the features.

## 📋 API Endpoints

### Web Interface
- `GET /` - Main web interface

### Authentication
- `POST /api/register` - Register a new user
- `POST /api/login` - Login user
- `POST /api/change-password` - Change user password

### Password Tools
- `POST /api/check-strength` - Check password strength
- `POST /api/generate-password` - Generate strong password

### Admin
- `GET /api/users` - Get all users (admin endpoint)

## 🔧 Usage Examples

### Python API Usage

```python
from password_authenticator import PasswordAuthenticator

# Create authenticator instance
auth = PasswordAuthenticator()

# Register a new user
result = auth.register_user("john_doe", "john@example.com", "MyStr0ng!P@ssw0rd")
print(result['message'])

# Login user
login_result = auth.login_user("john_doe", "MyStr0ng!P@ssw0rd")
if login_result['success']:
    print(f"Welcome {login_result['user']['username']}!")

# Check password strength
strength = auth.check_password_strength("password123")
print(f"Password strength: {strength['score']}/100")

# Generate strong password
strong_pwd = auth.generate_strong_password(16)
print(f"Generated password: {strong_pwd}")
```

### API Usage (JSON)

**Register User:**
```json
POST /api/register
{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "MyStr0ng!P@ssw0rd"
}
```

**Login:**
```json
POST /api/login
{
    "username": "john_doe",
    "password": "MyStr0ng!P@ssw0rd"
}
```

**Check Password Strength:**
```json
POST /api/check-strength
{
    "password": "MyStr0ng!P@ssw0rd"
}
```

## 🛡️ Security Features

### Password Requirements
- Minimum 8 characters (configurable)
- Must contain uppercase letters
- Must contain lowercase letters
- Must contain numbers
- Must contain special characters
- No common patterns (123, abc, qwe, etc.)
- No repeating characters (3+ in a row)

### Account Protection
- Account locking after 5 failed login attempts
- 30-minute lockout period
- Secure password hashing with bcrypt
- Input validation and sanitization

### Password Strength Scoring
- **0-39**: Weak (red)
- **40-69**: Medium (orange)
- **70-100**: Strong (green)

## 🎨 Web Interface Features

- **Modern Design**: Beautiful, responsive interface
- **Real-time Feedback**: Live password strength checking
- **Tabbed Interface**: Easy navigation between features
- **Visual Strength Meter**: Color-coded password strength indicator
- **Password Generator**: One-click strong password generation
- **User Dashboard**: View user information after login
- **Error Handling**: Clear error messages and suggestions

## 🔧 Configuration

You can customize the password requirements by modifying the `PasswordAuthenticator` class:

```python
auth = PasswordAuthenticator()
auth.min_password_length = 12  # Change minimum length
auth.require_uppercase = True   # Require uppercase letters
auth.require_lowercase = True   # Require lowercase letters
auth.require_numbers = True     # Require numbers
auth.require_special_chars = True  # Require special characters
```

## 📁 Project Structure

```
password-authenticator/
├── password_authenticator.py  # Core authentication class
├── app.py                     # Flask web application
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 🔒 Security Considerations

- **Production Use**: This is a demo implementation. For production use:
  - Replace in-memory storage with a proper database
  - Add HTTPS/SSL encryption
  - Implement proper session management
  - Add rate limiting and additional security headers
  - Use environment variables for sensitive configuration

- **Password Storage**: Passwords are hashed using bcrypt with random salts
- **Input Validation**: All inputs are validated and sanitized
- **Error Handling**: Secure error messages that don't leak information

## 🧪 Testing

Run the built-in demo to test all features:

```bash
python password_authenticator.py
```

This will demonstrate:
- Password strength analysis
- User registration
- User login
- Strong password generation

## 📝 License

MIT License - feel free to use this project for learning and development purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📞 Support

If you have any questions or need help, please open an issue or contact the maintainer.

---

**Happy coding! 🔐✨**
