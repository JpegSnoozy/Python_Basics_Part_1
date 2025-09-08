print("Time Converter","\n")
print("This program will tell you how much hours there is in the amount of time entered below.")

weeks = int(input("Enter amount of weeks: "))

weeks_to_hours = weeks * 7 * 24

if weeks < 0:
    print("Error: Please enter a positive number.","\n")
else:
#Here user is able to enter additional days.
    print("\n","Is there any additional days you would like enter?")
    option = str(input("Enter (yes)/(no): "))

    if option == "yes":
        print("Great!")
        days = int(input("Enter amount of days: "))
        print("\n")
        #Here it test wether the value is a negative number.
        if days < 0: 
            print("Error: Please enter a positive number.","\n")
        else: 
            days_to_hours = days * 24
            total_hours = weeks_to_hours + days_to_hours

            print("Total hours: ", total_hours)

    if option == "no":
        print ("Total hours(weeks): ", weeks_to_hours)