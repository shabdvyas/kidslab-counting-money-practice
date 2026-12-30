"""KidsLab Counting Money Practice - rupees, coins and change."""

# Denominations in paise to keep maths exact (100 paise = 1 rupee).
DENOMINATIONS = [200000, 50000, 20000, 10000, 5000, 2000, 1000, 500, 200, 100]

def rupees(paise):
    """Format paise as a rupee string like Rs. 12.50."""
    return f"Rs. {paise // 100}.{paise % 100:02d}"

def count_purse(coins):
    """Total a dict of {denomination_in_paise: how_many}."""
    return sum(denom * count for denom, count in coins.items())

def make_amount(target_paise):
    """Greedy fewest-coins breakdown for a target amount."""
    remaining = target_paise
    result = {}
    for denom in DENOMINATIONS:
        count, remaining = divmod(remaining, denom)
        if count:
            result[denom] = count
    return result

def describe(coins):
    parts = []
    for denom in sorted(coins, reverse=True):
        label = rupees(denom) if denom >= 100 else f"{denom} paise"
        parts.append(f"{coins[denom]} x {label}")
    return ", ".join(parts)

def change(price_paise, paid_paise):
    """Return change breakdown, or None if not enough was paid."""
    if paid_paise < price_paise:
        return None
    return make_amount(paid_paise - price_paise)

def shop_demo():
    print("\n--- At the Shop ---")
    basket = {"Notebook": 4500, "Pencil": 1000, "Eraser": 500, "Sticker": 2000}
    total = sum(basket.values())
    for item, price in basket.items():
        print(f"  {item:<10} {rupees(price)}")
    print(f"  {'TOTAL':<10} {rupees(total)}")
    paid = 10000
    print(f"You pay {rupees(paid)}. Change: {rupees(paid - total)}")
    print("  Change coins:", describe(change(total, paid)))

def main():
    print("=== KidsLab Counting Money Practice ===")
    purse = {1000: 2, 500: 3, 200: 4, 100: 5}  # Rs.10, Rs.5, Rs.2, Rs.1 coins
    print("In your purse:", describe(purse))
    print("Total:", rupees(count_purse(purse)))
    print("\nMaking Rs. 87 with fewest coins/notes:")
    print(" ", describe(make_amount(8700)))
    print("\nQuiz (answers shown):")
    print(f"  Q: 3 coins of Rs. 5 = ?  Answer: {rupees(3 * 500)}")
    print(f"  Q: Rs. 50 - Rs. 32 = ?  Answer: {rupees(5000 - 3200)}")
    shop_demo()

def extra_practice():
    """Saving goals and comparing amounts."""
    print("\n--- Extra Practice ---")
    goal, weekly = 50000, 5000  # Rs. 500 goal, saving Rs. 50 a week
    weeks = goal // weekly
    print(f"Saving {rupees(weekly)} a week reaches {rupees(goal)} in {weeks} weeks.")
    saved = 0
    for week in range(1, 5):
        saved += weekly
        print(f"  After week {week}: {rupees(saved)} saved")
    amounts = [2500, 10000, 7500, 500]
    print("Amounts smallest to largest:",
          ", ".join(rupees(a) for a in sorted(amounts)))
    coins = make_amount(3600)
    print(f"{rupees(3600)} needs {sum(coins.values())} coins/notes: {describe(coins)}")
    print("Tip: count the biggest coins first, then the small ones.")
    print("Always check your change before leaving the shop!")

if __name__ == "__main__":
    main()
    extra_practice()
