info=dict()
def robotinfo(n,t):
    
    info[n] = t


while True:
    choice = input("Enter 'a' to add a new entry or 'q' to quit: ")

    if choice.lower() == 'q':
        break
    elif choice.lower() == 'a':
        name=input ("enter your robot name ")
        turns=input ("enter the number of turnd for your robot")
        robotinfo(name,turns)
        
        
    else:
        print("Invalid choice")

print("info about robots")
print(info)

for name, turns in info.items():
    
    print(f"The name of the robot is {name} and it does {turns} turns")