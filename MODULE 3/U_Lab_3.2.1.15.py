print("Collatz Principle\n")
c0 = int(input("Enter a positive whole number: "))

while c0 != 0 and c0 > 0:
    #This excutes if the number entered is a even number
    if c0 % 2 == 0:

        c0 /= 2
        print (c0)

        #If that answer is a odd number then excutes this futher
        if c0 % 2 != 0:
            c0 = 3 * c0 + 1
            print(c0)

            c0 += 2

        

    #elif c0 % 2 != 0:

        #c0 = 3 * c0 + 1
        #print (c0)
        #break
    
    #elif c0 != 1:
        #c0 += 2
        #print (c0)
          
    #elif c0 == 1:
        #break