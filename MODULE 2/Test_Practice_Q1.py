print("Minutes Calculator: ")
days = int(input("Please enter number of days: "))

if days < 0:
    print("Error: Please enter positive number.")
         

hours = int(input("Please enter number of hours: "))

if hours < 0: 
    print("Error: Please enter positive number.")

days_to_minutes = days * 24 * 60
hours_to_minutes = hours * 60

total_minutes = days_to_minutes + hours_to_minutes

print("Your total minutes is: ", total_minutes)