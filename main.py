# PayUp - Expense Splitter
# Uses: variables, strings, user input, type conversion, arithmetic, f-strings

print("💸 Welcome to PayUp!")
print("Let's split the bill fairly.\n")

# --- User input (input() always returns a string) ---
group_name = input("What's the occasion? ")
bill_total = float(input("Total bill amount ($): "))
tip_percent = float(input("Tip percentage (e.g. 15): "))
num_people = int(input("How many people are splitting? "))

# --- Arithmetic ---
tip_amount = bill_total * (tip_percent / 100)
grand_total = bill_total + tip_amount
per_person = grand_total / num_people

# --- Output with f-strings ---
print("\n" + "=" * 32)
print(f"  PayUp Summary: {group_name}")
print("=" * 32)
print(f"Bill:          ${bill_total:.2f}")
print(f"Tip ({tip_percent:.0f}%):     ${tip_amount:.2f}")
print(f"Grand total:   ${grand_total:.2f}")
print(f"People:        {num_people}")
print("-" * 32)
print(f"Each person pays: ${per_person:.2f}")
print("=" * 32)
