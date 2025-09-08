print("Travel Cost Calculator", "\n")

transport = float(input("Enter transport expenses: R"))
accommodation = float(input("Enter accommodation expenses: R"))
meals = float(input("Enter cost of meals: R"))

subtotal = transport + accommodation + meals

print("\n","Subtotal: R", subtotal)

total = subtotal * 1.1
print("\n","Service Fees: 10%")
print("\n","Total After Service Fees", total)