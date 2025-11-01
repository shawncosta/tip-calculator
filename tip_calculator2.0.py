print("Welcome to the Tip Calculator")
# Keep asking until valid input
while True:
    try:
        bill = float(input("What was the total bill? $"))
        tip_percent = int(input("What percentage tip would you like to give? "))
        people = int(input("How many people are splitting the bill?"))
        break # exits the loop once everything works
    except ValueError:
        print("\n❌ Please enter numbers only. Try again.")

# Do the math
tip_total = bill * (tip_percent / 100)
total_bill = bill + tip_total
tip_per_person = tip_total / people
total_per_person = total_bill / people
bill_per_person = bill / people

# Output
print("\n----- Bill  Summary -----")
print("")
print(f"Total Bill: ${total_bill:.2f}")
print(f"Total Tip: ${tip_total:.2f}")
print("-------------------------")
print(f"Bill per Person:    ${bill_per_person:.2f}")
print(f"Tip per Person:   + ${tip_per_person:.2f}")
print("                  --------")
print(f"Total per Person: = ${total_per_person:.2f}")
print("-------------------------")
print("Have a great day!")
print("")