# average_withholding.py
# Program to calculate the average weekly tax withholding

def main():
    print("Weekly Average Tax Withholding Calculator")
    print("----------------------------------------")

    # Ask user how many weeks to calculate
    try:
        number_of_weeks = int(input("Enter the number of weeks: "))
    except ValueError:
        print("Invalid input. Please enter a whole number for weeks.")
        return

    if number_of_weeks <= 0:
        print("Number of weeks must be greater than 0.")
        return

    total_withholding = 0.0

    # Loop over each week
    for week in range(1, number_of_weeks + 1):
        # Get income for this week
        while True:
            try:
                income = float(input(f"Enter income for week {week}: "))
                if income < 0:
                    print("Income cannot be negative. Please try again.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a numeric value for income.")

        # Determine tax rate using selection structures
        if income < 500:
            tax_rate = 0.10
        elif income < 1500:  # income >= 500 implied by previous condition
            tax_rate = 0.15
        elif income < 2500:  # income >= 1500 implied by previous condition
            tax_rate = 0.20
        else:
            tax_rate = 0.30

        # Calculate withholding for this week
        weekly_withholding = income * tax_rate

        # Show result for that week
        print(f"Week {week} tax rate: {tax_rate * 100:.0f}%")
        print(f"Week {week} tax withholding: ${weekly_withholding:.2f}")
        print()

        # Add to total
        total_withholding += weekly_withholding

    # Compute average
    average_withholding = total_withholding / number_of_weeks

    # Final summary
    print("----------------------------------------")
    print(f"Total tax withholding over {number_of_weeks} week(s): ${total_withholding:.2f}")
    print(f"Average weekly tax withholding: ${average_withholding:.2f}")


# Run the program
if __name__ == "__main__":
    main()
