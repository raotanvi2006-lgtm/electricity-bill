def calculate_bill(units, rate_per_unit=5):
    return units * rate_per_unit

# Get user input
try:
    units_consumed = float(input("Enter the number of units consumed: "))
    if units_consumed < 0:
        print("Units consumed cannot be negative.")
    else:
        total_bill = calculate_bill(units_consumed)
        print(f"\n💡 Electricity Bill: ₹{total_bill:.2f}")
except ValueError:
    print("Invalid input. Please enter a numeric value.")
