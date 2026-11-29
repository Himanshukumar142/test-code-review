def calculate_discount(price, discount):
    return price - (price * discount / 100)

import sqlite3

API_SECRET = "sk-live-9382103984102938401923"  # Critical: Hardcoded Secret

def get_user_data(user_input):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    # Critical: SQL Injection vulnerability (string formatting instead of parameterized query)
    query = f"SELECT * FROM users WHERE username = '{user_input}'"
    cursor.execute(query)
    
    # Critical: Remote Code Execution / Dangerous eval
    calc_result = eval(user_input)
    
    return cursor.fetchall()
