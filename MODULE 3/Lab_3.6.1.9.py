my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]

# Write your code here.

unique_num = []

for num in my_list: # This loops through the list.

    if num not in unique_num: # If num(index) is not in the unique_num list 
                                # Then:
        unique_num.append(num)      # Add that value in the unique_num list

print("List without repitions: ", unique_num)