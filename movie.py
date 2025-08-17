# Movie Night Out Calculator
TAX_RATE = 0.075
CONCESSIONS_PRICE = 8.50

def calculate_ticket_price(age):
    """Determines the ticket price based on age."""
    if age <= 12:
        return 7.00
    elif age <= 64:
        return 12.00
    else:
        return 9.00

def main():
    print("Welcome to the Movie Night Out Calculator!\n")

    while True:
        try:
            age = int(input("Enter the customer's age: "))
        except ValueError:
            print("Invalid input. Please enter a valid number for age.")
            continue

        # Ask if the customer wants concessions
        wants_concessions = input("Would the customer like a concessions combo? (yes/no): ").strip().lower()
        if wants_concessions not in ['yes', 'no']:
            print("Invalid input. Please answer 'yes' or 'no'.")
            continue

        # Calculate ticket price
        ticket_price = calculate_ticket_price(age)

        # Add concessions if selected
        concessions_cost = CONCESSIONS_PRICE if wants_concessions == 'yes' else 0.00

        # Calculate subtotal, tax, and final total
        subtotal = ticket_price + concessions_cost
        tax = subtotal * TAX_RATE
        final_total = subtotal + tax

        # Display formatted receipt
        print("\n----- Receipt -----")
        print(f"Ticket Price:      ${ticket_price:,.2f}")
        print(f"Concessions:       ${concessions_cost:,.2f}")
        print(f"Subtotal:          ${subtotal:,.2f}")
        print(f"Tax (7.5%):        ${tax:,.2f}")
        print(f"Total Cost:        ${final_total:,.2f}")
        print("--------------------\n")

        # Ask to process another customer
        another = input("Would you like to process another customer? (yes/no): ").strip().lower()
        if another != 'yes':
            print("\nThank you for using the Movie Night Out Calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
