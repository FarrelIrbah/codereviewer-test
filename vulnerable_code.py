# vulnerable_code.py - Test file for CodeReviewer

import sqlite3
import random

# Security Issue 1: SQL Injection vulnerability
def get_user_by_id(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # Vulnerable: Using f-string in SQL query
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    
    return cursor.fetchone()

# Security Issue 2: Hardcoded secrets
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"
SECRET_TOKEN = "my-secret-token-12345"

# Security Issue 3: Using eval (dangerous)
def calculate(expression):
    return eval(expression)

# Performance Issue 1: Nested loops
def find_duplicates(list1, list2):
    duplicates = []
    for item1 in list1:
        for item2 in list2:
            if item1 == item2:
                duplicates.append(item1)
    return duplicates

# Performance Issue 2: String concatenation in loop
def build_message(items):
    message = ""
    for item in items:
        message += item + ", "
    return message

# Security Issue 4: Using insecure random
def generate_token():
    return str(random.randint(1000000, 9999999))

if __name__ == "__main__":
    print("Running vulnerable code...")
    user = get_user_by_id(1)
    result = calculate("2 + 2")
    token = generate_token()