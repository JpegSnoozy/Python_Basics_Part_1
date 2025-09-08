year = int(input("Enter a year: "))


# Write your code here.
if (year % 4) != 0:
    print("Common year")

elif (year % 100) != 0:
    print("Leap year")

elif (year % 400) != 0:
    print("Common year")

elif year < 1582: 
    print("Not within the Geogorian calendar period")

else: 
    print("Leap year")


