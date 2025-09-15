from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from password_authenticator import PasswordAuthenticator
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Initialize the password authenticator
auth = PasswordAuthenticator()

# HTML template for the web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Password Authenticator</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            padding: 40px;
            max-width: 500px;
            width: 100%;
        }
        
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        
        .header h1 {
            color: #333;
            margin-bottom: 10px;
            font-size: 2.5em;
        }
        
        .header p {
            color: #666;
            font-size: 1.1em;
        }
        
        .tabs {
            display: flex;
            margin-bottom: 30px;
            border-bottom: 2px solid #f0f0f0;
        }
        
        .tab {
            flex: 1;
            padding: 15px;
            text-align: center;
            cursor: pointer;
            border: none;
            background: none;
            font-size: 16px;
            font-weight: 600;
            color: #666;
            transition: all 0.3s ease;
        }
        
        .tab.active {
            color: #667eea;
            border-bottom: 3px solid #667eea;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
        }
        
        .form-group input {
            width: 100%;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 16px;
            transition: border-color 0.3s ease;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .btn {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s ease;
        }
        
        .btn:hover {
            transform: translateY(-2px);
        }
        
        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .strength-meter {
            margin-top: 10px;
            height: 8px;
            background: #f0f0f0;
            border-radius: 4px;
            overflow: hidden;
        }
        
        .strength-fill {
            height: 100%;
            transition: width 0.3s ease, background-color 0.3s ease;
            width: 0%;
        }
        
        .strength-weak { background-color: #ff4757; }
        .strength-medium { background-color: #ffa502; }
        .strength-strong { background-color: #2ed573; }
        
        .strength-text {
            margin-top: 5px;
            font-size: 14px;
            font-weight: 600;
        }
        
        .strength-weak-text { color: #ff4757; }
        .strength-medium-text { color: #ffa502; }
        .strength-strong-text { color: #2ed573; }
        
        .message {
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            font-weight: 600;
        }
        
        .message.success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }
        
        .message.error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }
        
        .suggestions {
            margin-top: 10px;
            font-size: 14px;
            color: #666;
        }
        
        .suggestions ul {
            margin-left: 20px;
        }
        
        .suggestions li {
            margin-bottom: 5px;
        }
        
        .generate-btn {
            background: #28a745;
            margin-top: 10px;
            padding: 10px;
            font-size: 14px;
        }
        
        .user-info {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
        }
        
        .user-info h3 {
            color: #333;
            margin-bottom: 15px;
        }
        
        .user-info p {
            margin-bottom: 8px;
            color: #666;
        }
        
        .hidden {
            display: none;
        }
        
        .email-validation {
            margin-top: 5px;
            font-size: 14px;
            font-weight: 600;
        }
        
        .email-valid {
            color: #2ed573;
        }
        
        .email-invalid {
            color: #ff4757;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔐 Password Authenticator</h1>
            <p>Secure password management and authentication</p>
        </div>
        
        <div class="tabs">
            <button class="tab active" onclick="switchTab('register')">Register</button>
            <button class="tab" onclick="switchTab('login')">Login</button>
            <button class="tab" onclick="switchTab('strength')">Check Strength</button>
        </div>
        
        <!-- Register Tab -->
        <div id="register" class="tab-content active">
            <form id="registerForm">
                <div class="form-group">
                    <label for="regUsername">Username</label>
                    <input type="text" id="regUsername" name="username" required>
                </div>
                
                <div class="form-group">
                    <label for="regEmail">Email</label>
                    <input type="email" id="regEmail" name="email" required oninput="validateEmail(this)">
                    <div class="email-validation" id="emailValidation"></div>
                </div>
                
                <div class="form-group">
                    <label for="regPassword">Password</label>
                    <input type="password" id="regPassword" name="password" required oninput="checkPasswordStrength(this.value)">
                    <div class="strength-meter">
                        <div class="strength-fill" id="strengthFill"></div>
                    </div>
                    <div class="strength-text" id="strengthText"></div>
                    <div class="suggestions" id="suggestions"></div>
                    <button type="button" class="btn generate-btn" onclick="generatePassword()">Generate Strong Password</button>
                </div>
                
                <button type="submit" class="btn">Register</button>
            </form>
        </div>
        
        <!-- Login Tab -->
        <div id="login" class="tab-content">
            <form id="loginForm">
                <div class="form-group">
                    <label for="loginUsername">Username</label>
                    <input type="text" id="loginUsername" name="username" required>
                </div>
                
                <div class="form-group">
                    <label for="loginPassword">Password</label>
                    <input type="password" id="loginPassword" name="password" required>
                </div>
                
                <button type="submit" class="btn">Login</button>
            </form>
            
            <div id="userInfo" class="user-info hidden">
                <h3>User Information</h3>
                <div id="userDetails"></div>
            </div>
        </div>
        
        <!-- Password Strength Tab -->
        <div id="strength" class="tab-content">
            <form id="strengthForm">
                <div class="form-group">
                    <label for="strengthPassword">Password to Check</label>
                    <input type="password" id="strengthPassword" name="password" required oninput="checkPasswordStrength(this.value)">
                    <div class="strength-meter">
                        <div class="strength-fill" id="strengthFill2"></div>
                    </div>
                    <div class="strength-text" id="strengthText2"></div>
                    <div class="suggestions" id="suggestions2"></div>
                </div>
                
                <button type="submit" class="btn">Check Strength</button>
            </form>
        </div>
        
        <div id="message" class="message hidden"></div>
    </div>

    <script>
        function switchTab(tabName) {
            // Hide all tab contents
            document.querySelectorAll('.tab-content').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Remove active class from all tabs
            document.querySelectorAll('.tab').forEach(tab => {
                tab.classList.remove('active');
            });
            
            // Show selected tab content
            document.getElementById(tabName).classList.add('active');
            
            // Add active class to clicked tab
            event.target.classList.add('active');
            
            // Clear messages
            hideMessage();
        }
        
        function showMessage(message, type) {
            const messageDiv = document.getElementById('message');
            messageDiv.textContent = message;
            messageDiv.className = `message ${type}`;
            messageDiv.classList.remove('hidden');
        }
        
        function hideMessage() {
            document.getElementById('message').classList.add('hidden');
        }
        
        function validateEmail(input) {
            const email = input.value.trim();
            const validationDiv = document.getElementById('emailValidation');
            
            if (email === '') {
                validationDiv.textContent = '';
                validationDiv.className = 'email-validation';
                return;
            }
            
            // Comprehensive email validation regex
            const emailRegex = /^[a-zA-Z0-9]([a-zA-Z0-9._-]*[a-zA-Z0-9])?@[a-zA-Z0-9]([a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}$/;
            
            if (emailRegex.test(email)) {
                validationDiv.textContent = '✓ Valid email format';
                validationDiv.className = 'email-validation email-valid';
            } else {
                validationDiv.textContent = '✗ Invalid email format';
                validationDiv.className = 'email-validation email-invalid';
            }
        }
        
        function checkPasswordStrength(password) {
            fetch('/api/check-strength', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ password: password })
            })
            .then(response => response.json())
            .then(data => {
                updateStrengthMeter(data);
            })
            .catch(error => {
                console.error('Error:', error);
            });
        }
        
        function updateStrengthMeter(data) {
            const strengthFill = document.getElementById('strengthFill') || document.getElementById('strengthFill2');
            const strengthText = document.getElementById('strengthText') || document.getElementById('strengthText2');
            const suggestions = document.getElementById('suggestions') || document.getElementById('suggestions2');
            
            if (strengthFill && strengthText && suggestions) {
                strengthFill.style.width = data.score + '%';
                
                let strengthClass = 'strength-weak';
                let strengthTextClass = 'strength-weak-text';
                let strengthLabel = 'Weak';
                
                if (data.score >= 70) {
                    strengthClass = 'strength-strong';
                    strengthTextClass = 'strength-strong-text';
                    strengthLabel = 'Strong';
                } else if (data.score >= 40) {
                    strengthClass = 'strength-medium';
                    strengthTextClass = 'strength-medium-text';
                    strengthLabel = 'Medium';
                }
                
                strengthFill.className = `strength-fill ${strengthClass}`;
                strengthText.textContent = `${strengthLabel} (${data.score}/100)`;
                strengthText.className = `strength-text ${strengthTextClass}`;
                
                if (data.suggestions && data.suggestions.length > 0) {
                    suggestions.innerHTML = '<strong>Suggestions:</strong><ul>' + 
                        data.suggestions.map(s => `<li>${s}</li>`).join('') + '</ul>';
                } else {
                    suggestions.innerHTML = '';
                }
            }
        }
        
        function generatePassword() {
            fetch('/api/generate-password', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ length: 16 })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    document.getElementById('regPassword').value = data.password;
                    checkPasswordStrength(data.password);
                }
            })
            .catch(error => {
                console.error('Error:', error);
            });
        }
        
        // Register form submission
        document.getElementById('registerForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            fetch('/api/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(data.message, 'success');
                    this.reset();
                    document.getElementById('strengthFill').style.width = '0%';
                    document.getElementById('strengthText').textContent = '';
                    document.getElementById('suggestions').innerHTML = '';
                } else {
                    showMessage(data.message, 'error');
                }
            })
            .catch(error => {
                showMessage('An error occurred', 'error');
                console.error('Error:', error);
            });
        });
        
        // Login form submission
        document.getElementById('loginForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            fetch('/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    showMessage(data.message, 'success');
                    document.getElementById('userInfo').classList.remove('hidden');
                    document.getElementById('userDetails').innerHTML = `
                        <p><strong>Username:</strong> ${data.user.username}</p>
                        <p><strong>Email:</strong> ${data.user.email}</p>
                        <p><strong>Created:</strong> ${new Date(data.user.created_at).toLocaleString()}</p>
                        <p><strong>Last Login:</strong> ${data.user.last_login ? new Date(data.user.last_login).toLocaleString() : 'Never'}</p>
                    `;
                } else {
                    showMessage(data.message, 'error');
                }
            })
            .catch(error => {
                showMessage('An error occurred', 'error');
                console.error('Error:', error);
            });
        });
        
        // Strength check form submission
        document.getElementById('strengthForm').addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData);
            
            fetch('/api/check-strength', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
                updateStrengthMeter(data);
                showMessage(`Password strength: ${data.score}/100`, data.is_strong ? 'success' : 'error');
            })
            .catch(error => {
                showMessage('An error occurred', 'error');
                console.error('Error:', error);
            });
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Serve the main web interface."""
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/register', methods=['POST'])
def register():
    """Register a new user."""
    try:
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        result = auth.register_user(username, email, password)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """Authenticate a user."""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        result = auth.login_user(username, password)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/check-strength', methods=['POST'])
def check_strength():
    """Check password strength."""
    try:
        data = request.get_json()
        password = data.get('password')
        
        strength = auth.check_password_strength(password)
        return jsonify(strength)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-password', methods=['POST'])
def generate_password():
    """Generate a strong password."""
    try:
        data = request.get_json()
        length = data.get('length', 16)
        
        password = auth.generate_strong_password(length)
        return jsonify({'success': True, 'password': password})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/change-password', methods=['POST'])
def change_password():
    """Change user password."""
    try:
        data = request.get_json()
        username = data.get('username')
        old_password = data.get('old_password')
        new_password = data.get('new_password')
        
        result = auth.change_password(username, old_password, new_password)
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users (admin endpoint)."""
    try:
        users = auth.get_all_users()
        return jsonify({'users': users})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🔐 Password Authenticator Server Starting...")
    print("📱 Web Interface: http://localhost:5000")
    print("🔧 API Endpoints:")
    print("   POST /api/register - Register new user")
    print("   POST /api/login - Login user")
    print("   POST /api/check-strength - Check password strength")
    print("   POST /api/generate-password - Generate strong password")
    print("   POST /api/change-password - Change user password")
    print("   GET /api/users - Get all users")
    print("\n🚀 Server running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
