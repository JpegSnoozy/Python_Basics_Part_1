#Boolean Values:
#Q1:
#print(5 > 3) # True
#print(10 == 4) # False
#print(bool(0)) # False
#print(bool("Hello")) # True

#Q2: 

#age = int(input("Enter your age: "))

#if age >= 18:

#    print(True)

#else: 
#    print(False)

#___________________________________________________

#Conditional Execution:
#Q1:

#number = int(input("Enter a number: "))

#if number > 0: 

#    print("Positive")

#elif number < 0: 

#    print("Negative")

#else: 

#    print("Zero")

#Q2:
#grade = int(input("Enter a number between 1 - 100: "))

#if grade >= 80:
#    print("Excellent")

#elif grade >= 50 and grade < 80: 
#    print("Pass")

#else: 
#    print("Fail")

#______________________________________________________________

#Loops:
#Q1:

#for i in range(1,11):
#    print(i)

#Q2:
#num = int(input("Enter a number: "))

#while  num != 0:

#   num = int(input("Enter a number: "))

#Q3:

#for i in range(1,101):
#    add = sum(i)

#    print(add)

#____________________________________________________

#List and List Processing

#Q1:

#nums = [10, 20, 30, 40, 50]

#print(nums[0], nums[4], sep ="\n")

#nums.append(60)

#nums.remove(30)

#print(sum(nums))

#Q2:

#numbers = []

#for i in range(5):

#    ent = int(input("Enter number: "))

#    if ent % 2 == 0:

#        print(ent)

#___________________________________________________

#Logical and Bitwise Operations:
#Q1:

#x = True
#y = False
#print(x and y) #False
#print(x or y)   # True
#print(not x) #False

#Q2:
#a = 6   # (110 in binary)
#b = 3   # (011 in binary)
            #
#print(a & b)   # 2
#print(a | b)   # 7
#print(a ^ b)   # 5
#print(~a)      # 1
#print(a << 1)  # 12
#print(a >> 1)  # 3

#Q3:
#enter = int(input("Enter a number: "))

#if enter % 2 == 0:
#    print("Even")

#_____________________________________________

#List:

numbers = []

for i in range(5):
    ent = int(input("Enter a number: "))
    numbers.append(ent)

above = [num for num in numbers if num > 10]
print("Numbers greater than 10: ", above)

print(sum(numbers))