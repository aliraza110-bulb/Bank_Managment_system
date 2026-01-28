import sqlite3
import os
import re
from datetime import datetime

DB_NAME = "bank.db"

def init_db():
    """Initialize database and create tables if they don't exist"""
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    # Create users table if not exists
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            phone TEXT,
            password TEXT,
            balance REAL
        )
    """)
    
    # Create transactions table if not exists
    c.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            type TEXT,
            amount REAL,
            recipient TEXT,
            timestamp TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    
    conn.commit()
    conn.close()

class Bank:
    def __init__(self):
        init_db()
        self.current_user = None

    def validate_input(self, name, email, password):
        """Validate user input with strong requirements and error handling"""
        try:
            if not name or not email or not password:
                return False, "All fields are required!"
            
            # Name validation
            if not isinstance(name, str) or len(name) < 2:
                return False, "Name must be at least 2 characters!"
            
            # Email validation using regex - comprehensive check
            if not isinstance(email, str) or not email:
                return False, "Email address is invalid!"
            
            email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_regex, email.strip().lower()):
                return False, "Please enter a valid email address (e.g., user@example.com)!"
            
            # Strong password validation
            if not isinstance(password, str) or len(password) < 8:
                return False, "Password must be at least 8 characters!"
            if not re.search(r'[a-z]', password):
                return False, "Password must contain lowercase letters!"
            if not re.search(r'[A-Z]', password):
                return False, "Password must contain uppercase letters!"
            if not re.search(r'\d', password):
                return False, "Password must contain numbers!"
            if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'\"<>,.?/]', password):
                return False, "Password must contain special characters (!@#$%^&*)!"
            
            return True, ""
        except Exception as e:
            return False, f"Validation error: {str(e)}"

    def register(self, name, email, password):
        """Register new user with comprehensive error handling"""
        try:
            valid, msg = self.validate_input(name, email, password)
            if not valid:
                return msg
            
            email = email.strip().lower()
            conn = sqlite3.connect(DB_NAME)
            c = conn.cursor()
            c.execute("INSERT INTO users (name, email, password, balance) VALUES (?, ?, ?, ?)",
                      (name, email, password, 0.0))
            conn.commit()
            conn.close()
            return "✓ Account created successfully! Starting balance: $0.00"
        except sqlite3.IntegrityError as e:
            if "email" in str(e).lower():
                return "✗ This email is already registered! Please use a different email."
            elif "name" in str(e).lower():
                return "✗ This username is already taken! Please try another name."
            return f"✗ Registration failed: {str(e)}"
        except sqlite3.OperationalError as e:
            return f"✗ Database error: {str(e)}"
        except Exception as e:
            return f"✗ Registration error: {str(e)}"

    def login(self, name, email, password):
        """Login user with error handling"""
        try:
            if not name or not email or not password:
                return False
            
            email = email.strip().lower()
            conn = sqlite3.connect(DB_NAME)
            c = conn.cursor()
            c.execute("SELECT * FROM users WHERE name=? AND email=? AND password=?", (name, email, password))
            user = c.fetchone()
            conn.close()
            
            if user:
                self.current_user = user
                return True
            return False
        except sqlite3.OperationalError as e:
            print(f"Database login error: {str(e)}")
            return False
        except Exception as e:
            print(f"Login error: {str(e)}")
            return False

    def get_balance(self):
        if self.current_user:
            return self.current_user[4]
        return 0.0

    def get_user_name(self):
        if self.current_user:
            return self.current_user[1]
        return ""

    def get_user_email(self):
        if self.current_user:
            return self.current_user[2]
        return ""

    def logout(self):
        self.current_user = None

    def add_cash(self, amount):
        """Deposit money with error handling"""
        try:
            if not self.current_user:
                return "✗ Please login first!"
            
            if amount is None:
                return "✗ Amount is required!"
            
            amount = float(amount)
            if amount <= 0:
                return "✗ Amount must be greater than 0!"
            if amount > 1000000:
                return "✗ Amount exceeds maximum limit!"
            
            new_balance = self.get_balance() + amount
            conn = sqlite3.connect(DB_NAME)
            c = conn.cursor()
            c.execute("UPDATE users SET balance=? WHERE id=?", (new_balance, self.current_user[0]))
            c.execute("INSERT INTO transactions (user_id, type, amount, timestamp) VALUES (?, ?, ?, ?)",
                      (self.current_user[0], "Deposit", amount, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
            conn.close()
            self.current_user = self.current_user[:4] + (new_balance,)
            return f"✓ Deposited ${amount:.2f} successfully!"
        except ValueError as e:
            return "✗ Invalid amount entered!"
        except sqlite3.OperationalError as e:
            return f"✗ Database error: {str(e)}"
        except Exception as e:
            return f"✗ Deposit error: {str(e)}"

    def transfer_cash(self, recipient_email, amount):
        """Transfer money with comprehensive error handling"""
        try:
            if not self.current_user:
                return "✗ Please login first!"
            
            if not recipient_email:
                return "✗ Recipient email is required!"
            
            if amount is None:
                return "✗ Amount is required!"
            
            amount = float(amount)
            if amount <= 0:
                return "✗ Amount must be greater than 0!"
            if amount > 1000000:
                return "✗ Amount exceeds maximum limit!"
            
            if amount > self.get_balance():
                return f"✗ Insufficient balance! Available: ${self.get_balance():.2f}"
            
            recipient_email = recipient_email.strip().lower()
            conn = sqlite3.connect(DB_NAME)
            c = conn.cursor()
            
            # Find recipient
            c.execute("SELECT * FROM users WHERE email=?", (recipient_email,))
            recipient = c.fetchone()
            
            if not recipient:
                conn.close()
                return "✗ Recipient email not found!"
            
            if self.current_user[0] == recipient[0]:
                conn.close()
                return "✗ Cannot transfer to yourself!"
            
            # Update sender balance
            sender_new = self.get_balance() - amount
            c.execute("UPDATE users SET balance=? WHERE id=?", (sender_new, self.current_user[0]))
            
            # Update recipient balance
            recipient_new = recipient[4] + amount
            c.execute("UPDATE users SET balance=? WHERE id=?", (recipient_new, recipient[0]))
            
            # Log transaction
            c.execute("INSERT INTO transactions (user_id, type, amount, recipient_email, timestamp) VALUES (?, ?, ?, ?, ?)",
                      (self.current_user[0], "Transfer", amount, recipient_email, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            
            conn.commit()
            conn.close()
            self.current_user = self.current_user[:4] + (sender_new,)
            return f"✓ Transferred ${amount:.2f} to {recipient_email}"
        except ValueError as e:
            return "✗ Invalid amount entered!"
        except sqlite3.OperationalError as e:
            return f"✗ Database error: {str(e)}"
        except Exception as e:
            return f"✗ Transfer error: {str(e)}"

    def get_transaction_history(self):
        if not self.current_user:
            return []
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute("SELECT type, amount, recipient, timestamp FROM transactions WHERE user_id=? ORDER BY id DESC LIMIT 10",
                  (self.current_user[0],))
        transactions = c.fetchall()
        conn.close()
        return transactions
