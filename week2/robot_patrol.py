dist = []
label = []

# Function to assign action based on distance
def assign_action(values):
    actions = []
    for v in values:
        if v < 10:
            actions.append("STOP")
        elif v < 15:
            actions.append("SLOW DOWN")
        else:
            actions.append("MOVE FORWARD")
    return actions

# Ask user for number of checkpoints
while True:
    try:
        checkpoints = int(input("Enter the number of checkpoints: "))

        if checkpoints <= 0:
            print("Please enter a positive integer greater than 0.")
            continue

        # Ask for distances
        for i in range(checkpoints):
            x = int(input(f"Enter the distance for checkpoint {i + 1}: "))
            dist.append(x)

        # Assign labels
        label = assign_action(dist)

        # Create dictionary
        y = dict(zip(dist, label))
        break

    except ValueError:
        print("Invalid input. Please enter an integer.")

print("Distances recorded:", dist)
print("Actions for each checkpoint:", y)