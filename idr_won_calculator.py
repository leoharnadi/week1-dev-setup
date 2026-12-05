import requests #for api call for live idr->won conversion rate

def main() -> None:
    res = requests.get("https://api.frankfurter.dev/v2/rate/idr/krw")
    data = res.json()
    total = data["rate"]

    IDR_TO_WON = 0.072 if not total else total  # Use live rate if available, otherwise default to 0.072
    while True:
        user_input = input(f"IDR to WON Calculator\nExchange Rate: {IDR_TO_WON}\n1. Use Calculator\n2. Exit App\nChoose an option: ").strip()

        if user_input not in ("1", "2"):
            print("Invalid input. Please enter 1 or 2.")
            continue

        if user_input == "2":
            print("Exiting app...")
            break

        while True:
            idr_amount = input("Enter amount in IDR: ").strip()
            if not idr_amount.isdigit():
                print("Invalid input. Please enter a numeric value.")
                continue

            idr_amount = float(idr_amount)
            won_amount = idr_amount * IDR_TO_WON
            print(f"{idr_amount:g} IDR is equal to {won_amount:.2f} WON.\n")
            break


if __name__ == "__main__":
    main()
