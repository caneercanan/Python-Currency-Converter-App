import requests

def get_exchange_rates(currency_code):
    try:

        url = f"https://api.exchangerate-api.com/v4/latest/{currency_code}"
        response = requests.get(url)
        data = response.json()
        return data["rates"]
    except Exception as e:
        print("Error:", e)
        return None

def convert_currency(amount,  to_currency, rates, currency_amount):
    return amount * rates[to_currency]

def main():
    currency_amount = input("Enter the currency code (e.g., USD, EUR, TRY): ")
    rates = get_exchange_rates(currency_amount)
    if rates is None:
        print("Exchange rates could not be retrieved. Please try again later.")
        return

    print("Current exchange rates:")
    for currency, rate in rates.items():
        print(f"{currency}: {rate}")

    print("\nTo perform currency conversion:")
    print("1. to TRY ")
    print("2. to USD")
    print("3. to EUR")
    print("4. to GBP")


    choice = input("Please select the operation you want to perform (1-4): ")

    try:
        choice = int(choice)
        if choice < 1 or choice > 4:
            print("Invalid option. Please enter a choice between 1 and 4.")
            return
    except ValueError:
        print("Invalid option. Please enter a numerical value.")
        return

    amount = float(input("Please enter the amount you want to convert: "))

    if choice == 1:
        result = convert_currency(amount, "TRY",  rates,currency_amount)
        print(f"TRY equıvalent of {amount} {currency_amount} is {result:.2f} .")
    elif choice == 2:
        result = convert_currency(amount, "USD", rates,currency_amount)
        print(f"USD equivalent of {amount} {currency_amount} is {result:.2f} .")
    elif choice == 3:
        result = convert_currency(amount,  "EUR", rates,currency_amount)
        print(f"EUR equivalent of {amount}  {currency_amount}  is {result:.2f} .")
    else :
        result = convert_currency(amount,  "GBP", rates,currency_amount)
        print(f"GBP equivalent of {amount} {currency_amount}  is {result:.2f} .")

if __name__ == "__main__":
    main()