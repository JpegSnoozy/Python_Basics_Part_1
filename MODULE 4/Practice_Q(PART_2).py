#Functions:

#def is_even(a):
#    if a % 2 == 0:
#        print(True)
    
#    elif a % 2 != 0: 

#        print(False)

#is_even(7)
#is_even(4)

#____________________________

#Tuples:

#students = ("Alice", "Bob", "Charlie", "David")

#print(students[3])

#students = []

#students.append("Eve")

#print(students)

#_____________________________

#Dictionaries:

#marks = {
#    "Math": 85, 
#    "Science": 90, 
#    "English": 78
#    }
#print(marks["Science"])

#marks["History"] = 88

#marks["Math"] = 95

#print(marks)

#_________________________________________

#Data Processing:

#temps = [20, 25, 30, 15, 10, 35, 40]

#maximum = max(temps)
#minimum = min(temps)

#count_days = [num for num in temps if num > 30]

#for i in range(len(temps)):

#    fah = temps[i] * 9/5 + 32

#    fah_con = [fah]

#print(fah_con)

#Exceptions:

#number = float(input("Please enter a number: "))

try: 
    print(10/0)

except ZeroDivisionError:

    print("You can't divide by zero!")

finally:

    print ("Program finished running")



