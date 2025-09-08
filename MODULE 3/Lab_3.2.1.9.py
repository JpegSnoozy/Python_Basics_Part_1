print("Guess the Word")

word = input("Enter any word here: ")
count = 0

while word.lower() != "chupacabra":

    #Allow user to enter any word of choice.
    word = input("Enter any word here: ")

    #displays a message if the person enters the correct word.
    if word.lower() == "chupacabra":
        print("You have successfully left the loop.")
        break
    #This continues the loop if the word is not correct.
    count += 1

