values = []

def printer(f):
    print(f)

for i in range(5):
    x = int(input(f"Enter a distance for your robots {i + 1}: "))  
    values.append(x)

lable =[""]*len(values)


for i in range(len(values)):
    if values[i] < 10:
        lable[i]= "STOP"
        
    elif values[i] < 15:
        lable[i] = "SLOW DOWN"
    else:
        lable[i] = "MOVE FORVARD"

final = dict(zip(values, lable))

printer(final)    
