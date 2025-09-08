blocks = int(input("Enter the number of blocks: "))

#
# Write your code here.
height = (-0.5)+ ((0.25- (2 * (-blocks)))** 0.5)

test_height = (height * 10)

if (test_height % 10) != 0:
    print("The height of the pyramid:", int(height))
    
else:
    print("The height of the pyramid:", int(height))

