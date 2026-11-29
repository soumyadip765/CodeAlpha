STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135,
}

def main():
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:", ", ".join(STOCK_PRICES))
    print("Type 'done' when you have finished adding stocks.\n")
    portfolio = {}
    while True:
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print(f"'{name}' is not available. Try one of: {', '.join(STOCK_PRICES)}")
            continue
        try:
            quantity = int(input(f"Quantity of {name}: "))
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Please enter a positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + quantity
    if not portfolio:
        print("No stocks entered.")
        return
    total = 0
    lines = ["Stock Portfolio Report", "-" * 40]
    for name, qty in portfolio.items():
        value = STOCK_PRICES[name] * qty
        total += value
        lines.append(f"{name:<6} {qty:>4} x ${STOCK_PRICES[name]:<5} = ${value:,}")
    lines.append("-" * 40)
    lines.append(f"Total investment: ${total:,}")
    report = "\n".join(lines)
    print("\n" + report)
    save = input("\nSave result to portfolio.txt? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt", "w") as f:
            f.write(report + "\n")
        print("Saved to portfolio.txt")

if __name__ == "__main__":
    main()