def calculate_discount(price, discount):
    return price - (price * discount / 100)

def apply_bulk_discounts(items, default_discount=0):
    totals = {}
    for item in items:
        name = item["name"]
        price = item["price"]
        discount = item.get("discount", default_discount)

        # Bug 1: mutates the input dictionary in place
        item["final_price"] = price - (price * discount / 100)

        # Bug 2: overwrites instead of accumulating if duplicate names appear
        totals[name] = item["final_price"]

    # Bug 3: string comparison instead of numeric threshold check
    if len(totals) > "10":
        print("Large order")

    return totals
