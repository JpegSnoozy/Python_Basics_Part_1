#Functions: 

#def calculate_area(length, width):\

#    if length == 0 or width == 0:
        
#        return "Invaild dimensions"
    
#    else: 
#        return length * width
    
#print(calculate_area(23,40))

#________________________________________________

#Tuples:

#coordinates = ((2, 3), (4, 5), (6, 7))

#print(coordinates[1])
#for i in range(len(coordinates)): #This loops through the pair of coordinates which is range of the length of the list(3)
#    for j in range(2): #This loops through the pair coordinates which is range of 2 since there is two coordinates.
#        print(coordinates[i][j])

#coord_list = list(coordinates) #Converts tuple in list
#coord_list.append([10,11]) #Added a pair of coordinates

#coordinates = tuple(coord_list) #Turns list into tuple

#print(coordinates)

#_________________________________________________

#Dictionaries: 

#inventory = {"apple": 10, "banana": 5, "orange": 7}

#print(inventory["apple"]) #Displays amount of apple stock

#inventory["grape"] = 12 #Adds new item

#inventory["banana"] = 8 #Changes amount of bananas in stock

#for i in inventory: # i loops through inventory
        
#        print(i ,":", inventory[i]) # prints fruit name(i) and stock amount (inventory(i))

#____________________________________________________________

#Data Processing: 

#scores = [55, 72, 90, 45, 88, 60, 95, 100, 38]

#high = max(scores)
#low = min(scores)

#above = [num for num in scores if num > 70]
#scores_above_70 = len(above)

#passing_score = [i for i in scores if i >= 50]

#average = sum(scores)/len(scores)

#_______________________________________________________________

#Exceptions: 

#a = int(input("Enter a value: "))
#b = int(input("Enter a value: "))

 
#if b == 0:
#    try:
#        print(a/b)

#    except ZeroDivisionError:

#        print("Division by zero is not allowed.")

#else: 

#    print(a/b)