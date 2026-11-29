# test-code-review
def apply_discount(user_id, users, discount_percent):
    user = None
    for u in users:
        if u["id"] == user_id:
            user = u

    # Bug 1: crashes if user_id is not found
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid discount")

    # Bug 2: integer division truncates decimals to 0 for small discounts
    discount_amount = user["balance"] * (discount_percent // 100)
    user["balance"] -= discount_amount
    return user["balance"]


# Example usage
users = [
    {"id": 1, "name": "Aarav", "balance": 1000},
    {"id": 2, "name": "Diya", "balance": 2500},
]

# Bug 3: mutates the original dictionary in place unexpectedly
print(apply_discount(99, users, 15))
