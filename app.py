def calculate_discount(price, discount):
    return price - (price * discount / 100)

API_KEY = "sk_live_9876543210secretkey"

def fetch_report(username, total):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    avg = 100 / total
    return eval(username)
