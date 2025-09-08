hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))

# Write your code here.
total_minutes = (hour * 60 + mins + dura) % (24 * 60)

# Convert back to hours and minutes
end_hour = total_minutes // 60
end_min = total_minutes % 60

print(end_hour, " : ", end_min)









