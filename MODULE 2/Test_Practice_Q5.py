print("Shopping Bill Calculator: \n")

clothes = float(input("Enter clothing cost: R"))
grocery = float(input("Enter grocery cost: R"))
electronics = float(input("Enter electronic cost: R"))

subtotal = clothes + grocery + electronics

print("\nSubtotal: R", subtotal)

vat_included_total = subtotal * 1.15

print("\nTotal with VAT included: R", round(vat_included_total, 2))
