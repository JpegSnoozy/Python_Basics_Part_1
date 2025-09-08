print("Rectangle Calculator","This will calculate the Perimeter and Area of a rectangle.", sep="\n")

length = float(input("Please enter the Length of the rectangle(cm): "))
#Added an if statement to detect if the user has entered a negative value or not. And if so it will display an error.
if length < 0:
    print("Error: Please enter a positive number.")
else:
    width = float(input("Please enter the Width of the rectangle(cm): "))

    if width < 0:
        print("Error: Please enter a positive number.")
    else:
        perimeter = 2 * (length + width)
        area = length * width

        print("\nPerimeter of rectangle: ", perimeter,"cm")
        print("\nArea of rectangle: ", area, "cm(**2)")