# currency_converter.py

# Simple currency converter using hard-coded exchange rates relative to USD

EXCHANGE_RATES = {
    "USD": 1.00,   # US Dollar
    "EUR": 0.92,   # Euro
    "GBP": 0.78,   # British Pound
    "JPY": 147.50, # Japanese Yen
    "AUD": 1.48,   # Australian Dollar
    "CAD": 1.35,   # Canadian Dollar
}

def show_supported_currencies():
    print("Supported currencies:")
    for code in EXCHANGE_RATES:
        print(f" - {code}")
    print()

def convert_currency(amount, from_currency, to_currency):
    """
    Convert amount from one currency to another using EXCHANGE_RATES.
    """
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {from_currency}")
    if to_currency not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {to_currency}")

    # Convert from source currency to USD, then to target currency
    amount_in_usd = amount / EXCHANGE_RATES[from_currency]
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_currency]
    return converted_amount

def main():
    print("=== Simple Currency Converter ===\n")
    show_supported_currencies()

    try:
        amount_str = input("Enter amount to convert: ")
        amount = float(amount_str)

        from_currency = input("From currency (e.g. USD, EUR): ").strip()
        to_currency = input("To currency (e.g. GBP, JPY): ").strip()

        result = convert_currency(amount, from_currency, to_currency)
        print(f"\n{amount:.2f} {from_currency.upper()} = {result:.2f} {to_currency.upper()}")
    except ValueError as e:
        print(f"Error: {e}")
    except ZeroDivisionError:
        print("Error: Invalid exchange rate (division by zero).")

if __name__ == "__main__":
    main()