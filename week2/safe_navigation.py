dist=[]
 
while True:
    try:
        checkpoints = int(input("Enter the number of checkpoints: "))

        for i in range (checkpoints):
            x = int(input("Enter the distance"))

            dist.append(x) 

        if checkpoints <= 0:
            print("Please enter a positive integer greater than 0.")
        else:
            break

    except ValueError:
        print("Invalid input. Please enter an integer.")

print("Distances recorded:", dist)